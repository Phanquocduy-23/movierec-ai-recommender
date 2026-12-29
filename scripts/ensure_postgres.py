"""Kiểm tra kết nối trước khi mở web. Chỉ khởi động cụm cục bộ được chỉ định."""
import os
from pathlib import Path
import subprocess
import sys
import time

from dotenv import dotenv_values
from sqlalchemy import create_engine, text
from sqlalchemy.engine import make_url
from sqlalchemy.exc import SQLAlchemyError

BACKEND = Path(__file__).resolve().parents[1] / "backend"
START_TIMEOUT = 120


def start_local(data, binaries, url):
    directory = Path(data).resolve()
    ctl = Path(binaries) / "pg_ctl.exe"
    if not (directory / "PG_VERSION").is_file() or not ctl.is_file():
        raise SystemExit("Kiểm tra MOVIEREC_PGDATA và MOVIEREC_PGBIN trong backend/.env.")
    command = [str(ctl), "-D", str(directory)]
    status = subprocess.run([*command, "status"], stdout=subprocess.DEVNULL).returncode
    if status not in (0, 3):
        raise SystemExit("Không kiểm tra được cụm PostgreSQL cục bộ.")

    # pg_ctl báo tiến trình đang chạy ngay cả khi PostgreSQL còn phục hồi.
    probe = ctl.with_name("pg_isready.exe")
    if probe.is_file():
        port = str(url.port or 5432)
        args = [str(probe), "-q", "-h", url.host, "-p", port, "-t", "2"]
        if url.username:
            args.extend(["-U", url.username])
        if url.database:
            args.extend(["-d", url.database])
        result = subprocess.run(args).returncode
        if status == 3 and result in (0, 1):
            raise SystemExit(f"Cổng {port} đã có PostgreSQL nhưng chưa xác nhận đúng cụm. "
                             "Kiểm tra bản demo và backend/.env.")
        if status == 0 and result == 1:
            print("PostgreSQL đang khởi động. Vui lòng chờ, đừng đóng cửa sổ.", flush=True)
            deadline = time.monotonic() + START_TIMEOUT
            while result == 1 and time.monotonic() < deadline:
                time.sleep(1)
                result = subprocess.run(args).returncode
            if result == 1:
                raise SystemExit(f"PostgreSQL chưa sẵn sàng sau {START_TIMEOUT} giây. Hãy kiểm tra nhật ký.")

    if status == 3:
        # Trên Windows, nhật ký mở trong PGDATA có thể chặn fsync lúc phục hồi.
        log = directory.with_name(directory.name + ".log")
        print(f"Đang mở PostgreSQL. Vui lòng chờ tối đa {START_TIMEOUT} giây, đừng đóng cửa sổ.",
              flush=True)
        started = subprocess.run([*command, "-l", str(log), "-w", "-t", str(START_TIMEOUT), "start"])
        if started.returncode:
            raise SystemExit(f"PostgreSQL chưa sẵn sàng. Xem nhật ký tại {log}.")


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
        start_local(config["MOVIEREC_PGDATA"], config.get("MOVIEREC_PGBIN") or "", url)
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
