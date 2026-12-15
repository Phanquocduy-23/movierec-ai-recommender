"""Kiểm tra kết nối trước khi mở web. Chỉ khởi động cụm cục bộ được chỉ định."""
import os
from pathlib import Path
import subprocess
import sys

from dotenv import dotenv_values
from sqlalchemy import create_engine, text
from sqlalchemy.engine import make_url
from sqlalchemy.exc import SQLAlchemyError

BACKEND = Path(__file__).resolve().parents[1] / "backend"


def start_local(data, binaries):
    directory = Path(data)
    ctl = Path(binaries) / "pg_ctl.exe"
    if not (directory / "PG_VERSION").is_file() or not ctl.is_file():
        raise SystemExit("Kiểm tra MOVIEREC_PGDATA và MOVIEREC_PGBIN trong backend/.env.")
    command = [str(ctl), "-D", str(directory)]
    status = subprocess.run([*command, "status"], stdout=subprocess.DEVNULL).returncode
    if status == 3:
        subprocess.run([*command, "-l", str(directory / "server.log"), "-w", "-t", "30", "start"],
                       check=True)
    elif status != 0:
        raise SystemExit("Không kiểm tra được cụm PostgreSQL cục bộ.")


def main():
    config = {**dotenv_values(BACKEND / ".env"), **os.environ}
    if not config.get("DATABASE_URL"):
        raise SystemExit("Thiếu DATABASE_URL. Hãy cấu hình backend/.env theo README.md.")
    url = make_url(config["DATABASE_URL"])
    if url.get_backend_name() == "sqlite":
        return
    if url.get_backend_name() != "postgresql":
        raise SystemExit("DATABASE_URL không hợp lệ.")
    if config.get("MOVIEREC_PGDATA") and url.host in {"127.0.0.1", "localhost", "::1"}:
        start_local(config["MOVIEREC_PGDATA"], config.get("MOVIEREC_PGBIN") or "")
    engine = create_engine(url, connect_args={"connect_timeout": 5})
    with engine.connect() as conn:
        if not conn.scalar(text("SELECT to_regclass('movies') IS NOT NULL")):
            raise SystemExit("Chưa có bảng phim. Hãy chuyển dữ liệu hoặc khởi tạo theo README.md.")
    print("PostgreSQL sẵn sàng.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, SQLAlchemyError, ValueError, subprocess.CalledProcessError):
        sys.exit("Không kết nối được PostgreSQL. Kiểm tra backend/.env và nhật ký máy chủ.")
