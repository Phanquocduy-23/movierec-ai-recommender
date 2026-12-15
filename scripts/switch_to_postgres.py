"""Dùng cơ sở dữ liệu PostgreSQL đã tạo sẵn và được cấp quyền."""
from setup_and_seed import main
import sys

if __name__ == "__main__":
    if len(sys.argv) != 1:
        raise SystemExit("Đặt DATABASE_URL trong môi trường và chạy không kèm tham số.")
    sys.argv.extend(["--database", "postgresql"])
    main()
