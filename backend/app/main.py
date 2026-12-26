import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from sqlalchemy import inspect, select, text
from sqlalchemy.exc import SQLAlchemyError

from .config import settings
from .database import Base, SessionLocal, engine
from .models import Role
from .security import COOKIE
from .services.importer import MAX_ZIP
from .routers import admin, auth, movies, ratings, recommendations

logging.basicConfig(level=logging.INFO)
log = logging.getLogger("movierec")

@asynccontextmanager
async def lifespan(_app: FastAPI):
    ensure_roles()
    yield


app = FastAPI(title="MovieRec API", version="1.0.0", lifespan=lifespan,
              description="Website gợi ý phim cá nhân hóa - lọc cộng tác (Item-based KNN, SVD)")

app.add_middleware(CORSMiddleware, allow_origins=settings.cors_list, allow_credentials=True,
                   allow_methods=["*"], allow_headers=["*"])

@app.middleware("http")
async def protect_api(request: Request, call_next):
    headers = request.headers
    origin = headers.get("origin")
    writing = request.method not in {"GET", "HEAD", "OPTIONS"}
    url = request.url.path.rstrip("/")
    if writing and origin and origin not in settings.cors_list and origin != str(request.base_url).rstrip("/"):
        return JSONResponse({"detail": "Nguồn yêu cầu không được phép"}, status_code=403)
    if writing and COOKIE in request.cookies and "authorization" not in headers and headers.get("x-movierec") != "web":
        return JSONResponse({"detail": "Thiếu xác nhận từ ứng dụng"}, status_code=403)
    if writing and url == "/api/admin/import":
        length = headers.get("content-length", "")
        if not length.isdigit() or "transfer-encoding" in headers:
            return JSONResponse({"detail": "Cần xác định kích thước gói tải lên"}, status_code=411)
        if int(length) > MAX_ZIP + 65536:
            return JSONResponse({"detail": "Gói tải lên quá lớn"}, status_code=413)
    try:
        response = await call_next(request)
    except Exception as exc:
        log.error("API failure (%s)", type(exc).__name__)
        response = JSONResponse({"detail": "Không xử lý được yêu cầu. Vui lòng thử lại."}, status_code=500)
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Referrer-Policy"] = "no-referrer"
    if url.startswith("/api/"):
        response.headers["Cache-Control"] = "no-store"
        response.headers["Content-Security-Policy"] = "default-src 'none'; frame-ancestors 'none'"
    return response


@app.exception_handler(RequestValidationError)
async def validation_error(request: Request, exc: RequestValidationError):
    errors = [{"loc": e["loc"], "msg": e["msg"], "type": e["type"]} for e in exc.errors()]
    return JSONResponse({"detail": errors}, status_code=422)


for r in (auth.router, movies.router, ratings.router, recommendations.router, admin.router):
    app.include_router(r)

settings.experiments_dir.mkdir(parents=True, exist_ok=True)
app.mount("/static/experiments", StaticFiles(directory=settings.experiments_dir), name="experiments")


@app.exception_handler(SQLAlchemyError)
async def db_error_handler(request: Request, exc: SQLAlchemyError):
    # Không trả chi tiết kết nối/SQL ra ngoài
    log.error("Database error (%s)", type(exc).__name__)
    return JSONResponse(status_code=500, content={"detail": "Lỗi cơ sở dữ liệu, vui lòng thử lại sau"})


def ensure_roles():
    try:
        Base.metadata.create_all(engine)
        cols = {c["name"] for c in inspect(engine).get_columns("ratings")}
        if "comment" not in cols:
            with engine.begin() as conn:
                conn.execute(text("ALTER TABLE ratings ADD COLUMN comment TEXT"))
        with SessionLocal() as db:
            for name, desc in (("user", "Người dùng"), ("admin", "Quản trị viên")):
                if not db.scalar(select(Role).where(Role.name == name)):
                    db.add(Role(name=name, description=desc))
            db.commit()
    except SQLAlchemyError:
        log.warning("Chưa tạo được roles - hãy chạy 'alembic upgrade head' trước")


@app.get("/api/health")
def health():
    db_ok = True
    try:
        with SessionLocal() as db:
            db.execute(text("SELECT 1"))
    except SQLAlchemyError:
        db_ok = False
    return {"status": "ok", "database": db_ok}
