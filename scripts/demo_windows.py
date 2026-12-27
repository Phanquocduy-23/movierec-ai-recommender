"""Bộ cài cho bản ZIP MovieRec. Chỉ quản lý cụm PostgreSQL tạo trong bản giải nén này."""
import os
import secrets
import shutil
import socket
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STATE = ROOT / '.demo'
DATA = STATE / 'pg'
MARK = STATE / 'root.txt'
BIN = STATE / 'pgbin.txt'
ENV = ROOT / 'backend' / '.env'
READY = STATE / 'ready'
DBNAME = 'movierec_demo'
LOCAL = '127.0.0.1'


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def script(cmd, **kwargs):
    return subprocess.run([str(v) for v in cmd], check=True, **kwargs)


def own_folder():
    require(MARK.is_file() and MARK.read_text('utf8') == str(ROOT)
            and not STATE.is_symlink() and STATE.resolve() == STATE and DATA.resolve() == DATA,
            'Sai thư mục bản demo. Hãy quay về nơi cài ban đầu hoặc giải nén mới.')
    require(BIN.is_file(), 'Thiếu thông tin PostgreSQL. Giải nén ZIP vào thư mục mới.')
    return Path(BIN.read_text('utf8'))


def available(port):
    with socket.socket() as test:
        test.setsockopt(socket.SOL_SOCKET, socket.SO_EXCLUSIVEADDRUSE, 1)
        test.bind((LOCAL, port))
        return test.getsockname()[1]


def web_ports():
    for port in [8000, 5173]:
        try:
            available(port)
        except OSError:
            raise SystemExit(f'Cổng {port} đang bận. Đóng phiên web cũ của bạn trước khi tiếp tục.')


def start(bin_dir):
    command = [bin_dir / 'pg_ctl.exe', '-D', DATA]
    status = subprocess.run(command + ['status'], stdout=subprocess.DEVNULL).returncode
    require(status in (0, 3), 'Không kiểm tra được trạng thái PostgreSQL.')
    if status == 3:
        script(command + ['-l', STATE / 'pg.log', '-w', '-t', '45', 'start'])


def stop():
    binary = own_folder()
    cmd = [binary / 'pg_ctl.exe', '-D', DATA]
    status = subprocess.run(cmd + ['status'], stdout=subprocess.DEVNULL).returncode
    require(status in (0, 3), 'Kiểm tra lại PostgreSQL của bản demo.')
    if status == 0:
        script(cmd + ['-m', 'fast', '-w', '-t', '45', 'stop'])
    print('Đã dừng PostgreSQL của bản demo. Dữ liệu vẫn được giữ lại.')


def configured():
    from dotenv import dotenv_values
    from sqlalchemy.engine import make_url
    from sqlalchemy.exc import ArgumentError
    binary = own_folder()
    require(ENV.is_file() and not ENV.is_symlink(), 'Thiếu backend/.env của bản demo.')
    values = dotenv_values(ENV, interpolate=False)
    address = values.get('DATABASE_URL')
    require(address and values.get('JWT_SECRET'), 'Thiếu backend/.env của bản demo.')
    try:
        url = make_url(address)
    except (ValueError, ArgumentError):
        raise SystemExit('Địa chỉ PostgreSQL của bản demo không hợp lệ.') from None
    require(url.host == LOCAL and url.database == DBNAME and url.username == 'demo_app'
            and url.drivername == 'postgresql+psycopg2' and not url.query
            and values.get('MOVIEREC_PGDATA') and values.get('MOVIEREC_PGBIN')
            and url.port == int((STATE/'port').read_text())
            and Path(values['MOVIEREC_PGDATA']).resolve() == DATA
            and Path(values['MOVIEREC_PGBIN']).resolve() == binary,
            'Cấu hình không thuộc bản demo này. Không ghi dữ liệu.')
    return binary, url


def prepare():
    import psycopg2

    paths = [Path(os.getenv('ProgramFiles', 'C:/Program Files')) / 'PostgreSQL/17/bin']
    if os.getenv('PG17_BIN'):
        paths.insert(0, Path(os.environ['PG17_BIN']))
    ctl = shutil.which('pg_ctl.exe')
    if ctl:
        paths.append(Path(ctl).parent)
    binary = next((p.resolve() for p in paths if (p/'pg_ctl.exe').is_file()
                   and (p/'initdb.exe').is_file()), None)
    require(binary, 'Cần PostgreSQL 17. Nếu cài nơi khác, đặt PG17_BIN đến thư mục bin.')
    ver = subprocess.check_output([binary/'pg_ctl.exe','--version']).decode('ascii','ignore').strip()
    print(ver)
    require(' 17.' in ver, 'Cần PostgreSQL 17, bản kiểm thử là 17.11.')
    require(not ENV.exists() and not STATE.exists(), 'Có cấu hình cũ. Hãy giải nén vào thư mục trống.')
    try:
        port = available(55433)
    except OSError:
        port = available(0)
    STATE.mkdir()
    MARK.write_text(str(ROOT), encoding='utf8')
    BIN.write_text(str(binary), encoding='utf8')
    (STATE/'port').write_text(str(port))
    secret, password = secrets.token_hex(32), secrets.token_hex(32)
    pwfile = STATE/'init.tmp'
    try:
        with pwfile.open('x', encoding='ascii') as f:
            f.write(secret + '\n')
        script([binary/'initdb.exe','-D',DATA,'-U','local_owner','--encoding=UTF8',
                '--locale=C','--auth=scram-sha-256','--pwfile='+str(pwfile)],
               stdout=subprocess.DEVNULL)
    finally:
        pwfile.unlink(missing_ok=True)
    with (DATA/'postgresql.conf').open('a',encoding='ascii') as f:
        f.write(f"\nlisten_addresses = '{LOCAL}'\nport = {port}\n")
    start(binary)
    db = psycopg2.connect(host=LOCAL, port=port, user='local_owner', password=secret,
                          dbname='postgres', connect_timeout=6)
    try:
        db.autocommit = True
        with db.cursor() as cur:
            cur.execute('SHOW data_directory')
            require(Path(cur.fetchone()[0]).resolve() == DATA, 'Sai cụm PostgreSQL.')
            cur.execute('CREATE ROLE demo_app LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE PASSWORD %s', (password,))
            cur.execute('CREATE DATABASE movierec_demo OWNER demo_app')
            cur.execute('CREATE ROLE demo_owner NOLOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE')
    finally:
        db.close()
    with ENV.open('x',encoding='utf8') as f:
        f.write(f'DATABASE_URL=postgresql+psycopg2://demo_app:{password}@{LOCAL}:{port}/{DBNAME}\n')
        f.write('JWT_SECRET='+secrets.token_hex(32)+'\n')
        f.write(f'MOVIEREC_PGDATA="{DATA.as_posix()}"\nMOVIEREC_PGBIN="{binary.as_posix()}"\n')


    return secret


def restrict_runtime(url, secret):
    """On a fresh private cluster only, separate schema ownership from API access."""
    import psycopg2
    db = psycopg2.connect(host=LOCAL, port=url.port, dbname=DBNAME, user='local_owner',
                          password=secret, connect_timeout=6)
    try:
        with db, db.cursor() as cur:
            cur.execute('SHOW data_directory')
            require(Path(cur.fetchone()[0]).resolve() == DATA, 'Sai cụm PostgreSQL.')
            cur.execute('REASSIGN OWNED BY demo_app TO demo_owner')
            cur.execute('REVOKE CREATE ON SCHEMA public FROM PUBLIC')
            cur.execute('GRANT USAGE ON SCHEMA public TO demo_app')
            cur.execute('GRANT SELECT, INSERT, UPDATE, DELETE ON ALL TABLES IN SCHEMA public TO demo_app')
            cur.execute('GRANT USAGE, SELECT ON ALL SEQUENCES IN SCHEMA public TO demo_app')
    finally:
        db.close()


def verify(url):
    import psycopg2
    db = psycopg2.connect(host=LOCAL, port=url.port, dbname=DBNAME, user=url.username,
                          password=url.password, connect_timeout=6)
    try:
        with db.cursor() as cur:
            cur.execute("""SELECT current_setting('server_version'),
                        (SELECT count(*) FROM pg_tables WHERE schemaname='public' AND tablename <> 'alembic_version'),
                        (SELECT count(*) FROM movies), (SELECT count(*) FROM dataset_ratings),
                        (SELECT count(*) FROM ratings), (SELECT count(*) FROM users)""")
            v, tables, movies, raw, web, users = cur.fetchone()
            print(f'PostgreSQL {v} | {tables} bảng | {movies} phim | {raw} điểm MovieLens | {web} điểm web | {users} tài khoản')
            cur.execute("SELECT version, path FROM model_versions WHERE status='active'")
            active = cur.fetchall()
            require(tables == 15 and len(active) == 1 and Path(active[0][1]).exists(),
                    'Kiểm tra lại cấu trúc bảng và mô hình được phát hành.')
            if not READY.exists():
                cur.execute("""SELECT count(*), count(*) FILTER (WHERE column_default LIKE 'timezone(%')
                               FROM information_schema.columns
                               WHERE table_schema='public' AND table_name <> 'alembic_version'
                                 AND column_default IS NOT NULL AND column_default NOT LIKE 'nextval(%'""")
                require(cur.fetchone() == (30, 11), 'Kiểm tra mặc định của 30 cột và 11 mốc UTC.')
                require((movies,raw,web,users)==(9742,100836,38,4),'Dữ liệu ban đầu không khớp.')
            print('Mô hình đang hoạt động:',active[0][0])
    finally:
        db.close()


def main():
    os.chdir(ROOT)
    if len(sys.argv) != 2:
        raise SystemExit('Hãy mở tệp .bat tương ứng ở thư mục gốc.')
    action = sys.argv[1]
    if action == 'stop':
        stop()
        return
    require(action in ('install','check','start'), 'Lệnh không hợp lệ.')
    if action != 'check':
        web_ports()
    secret = None
    if action == 'install' and not STATE.exists():
        print('Khởi tạo cụm PostgreSQL riêng cho MovieRec...')
        secret = prepare()
    binary, url = configured()
    if not READY.exists():
        require(action == 'install', 'Chạy CAI_DAT_DEMO.bat trước.')
        require(secret is not None, 'Cài đặt dở dang. Hãy giải nén vào thư mục mới.')
        start(binary)
        print('Đang nhập MovieLens và huấn luyện mô hình...')
        # Pin the seed subprocess to the URL checked above even if the caller has a DATABASE_URL.
        env = dict(os.environ, DATABASE_URL=url.render_as_string(hide_password=False))
        script([sys.executable, '-X', 'utf8', ROOT / 'scripts/setup_and_seed.py',
                '--database', 'postgresql'], env=env)
        restrict_runtime(url, secret)
        verify(url)
        READY.write_text('MovieRec 235019\n')
    else:
        start(binary)
        verify(url)
    if action == 'install':
        print('Cài đặt xong. Mở run_web.bat để chạy MovieRec.')


if __name__ == '__main__':
    try:
        main()
    except (OSError, subprocess.CalledProcessError, ValueError) as e:
        sys.exit(f'Lỗi cài đặt hoặc khởi động ({type(e).__name__}). Xem thông báo trên và hướng dẫn đi kèm.')
