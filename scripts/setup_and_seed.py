"""Khởi tạo bản demo cục bộ từ dữ liệu đi kèm. Giữ nguyên các cấu hình đã có."""
import argparse
import os
from pathlib import Path
import secrets
import subprocess
import sys

from dotenv import dotenv_values

ROOT = Path(__file__).resolve().parents[1]
BACKEND = ROOT / "backend"
ENV_FILE = BACKEND / ".env"


def configure(env_file, database, existing_url):
    """Không thay đổi tệp cấu hình có sẵn hoặc tự tạo vai trò PostgreSQL."""
    config = dotenv_values(env_file) if env_file.exists() else {}
    url = existing_url or config.get("DATABASE_URL")
    if not url and database == "sqlite" and not env_file.exists():
        db = (ROOT / "data" / "movierec.db").as_posix()
        url = "sqlite:///" + db
    if not url or url.split(":", 1)[0].split("+")[0] != database:
        raise SystemExit("Cần DATABASE_URL đúng loại CSDL đã chọn. Giữ nguyên backend/.env.")
    if not env_file.exists() and not existing_url:
        with env_file.open("x", encoding="utf-8") as fp:
            fp.write(f'DATABASE_URL="{url}"\n')
            fp.write(f"JWT_SECRET={secrets.token_hex(32)}\n")
    return url


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--database", choices=["sqlite", "postgresql"], default="postgresql")
    args = parser.parse_args()
    raw = ROOT / "data/raw/ml-latest-small"
    if not all((raw / name).is_file() for name in ("movies.csv", "ratings.csv", "links.csv", "tags.csv")):
        raise SystemExit("Thiếu dữ liệu gốc. Chạy python ml/download_data.py trước.")
    url = configure(ENV_FILE, args.database, os.getenv("DATABASE_URL"))
    subprocess.run([sys.executable, "-X", "utf8", "-m", "app.scripts.seed", "all"],
                   cwd=BACKEND, env={**os.environ, "DATABASE_URL": url}, check=True)
    print("Đã khởi tạo demo. Các kết quả thực nghiệm ngoại tuyến được giữ nguyên.")


if __name__ == "__main__":
    main()
