from collections import OrderedDict
from threading import Lock
from time import monotonic, time
from secrets import token_urlsafe
from fastapi import HTTPException
from datetime import timedelta

import bcrypt
import jwt

from .config import settings
from .models import utcnow


def hash_password(password: str) -> str:
    if len(password.encode("utf8")) > 72:
        raise HTTPException(422, "Mật khẩu dài quá 72 byte UTF-8")
    return bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")


def verify_password(password: str, hashed: str) -> bool:
    try:
        return bcrypt.checkpw(password.encode("utf-8"), hashed.encode("utf-8"))
    except ValueError:
        return False


# Local deployment runs one API process. Restarting it closes all sessions.
_lock = Lock()
_sessions = OrderedDict()
_attempts = OrderedDict()
COOKIE = "movierec_session"


def login_attempt(identity: str, address: str):
    """Reserve a slot before bcrypt so simultaneous attempts also count."""
    now = monotonic()
    keys = [("account", identity.casefold()), ("address", address)]
    with _lock:
        for key, limit in zip(keys, (5, 40)):
            times = [t for t in _attempts.get(key, []) if t > now - 300]
            if len(times) >= limit:
                delay = max(1, int(times[0] + 301 - now))
                raise HTTPException(429, f"Đăng nhập sai nhiều lần. Thử lại sau {delay} giây.",
                                    headers={"Retry-After": str(delay)})
            _attempts[key] = times
            _attempts.move_to_end(key)
        for key in keys:
            _attempts[key].append(now)
        while len(_attempts) > 8192:
            _attempts.popitem(last=False)
    return keys, now


def login_success(ticket):
    keys, timestamp = ticket
    with _lock:
        _attempts.pop(keys[0], None)
        times = _attempts.get(keys[1], [])
        if timestamp in times:
            times.remove(timestamp)


def create_access_token(user_id: int, role: str) -> str:
    now = utcnow()
    token_id = token_urlsafe(24)
    payload = {"sub": str(user_id), "role": role, "iat": now, "jti": token_id,
               "exp": now + timedelta(minutes=settings.jwt_expire_minutes)}
    encoded = jwt.encode(payload, settings.jwt_secret, algorithm=settings.jwt_algorithm)
    with _lock:
        timestamp = time()
        while _sessions and (len(_sessions) >= 10000 or next(iter(_sessions.values()))[1] <= timestamp):
            _sessions.popitem(last=False)
        _sessions[token_id] = (user_id, timestamp + settings.jwt_expire_minutes * 60)
    return encoded


def decode_token(token: str) -> dict:
    payload = jwt.decode(token, settings.jwt_secret, algorithms=[settings.jwt_algorithm],
                         options={"require": ["sub", "jti", "exp", "iat"]})
    with _lock:
        entry = _sessions.get(payload["jti"])
    if not entry or str(entry[0]) != payload["sub"]:
        raise jwt.InvalidTokenError("Phiên đã kết thúc")
    return payload


def revoke(token):
    if token:
        try:
            key = decode_token(token)["jti"]
        except jwt.PyJWTError:
            return
        with _lock:
            _sessions.pop(key, None)


def revoke_user(user_id):
    with _lock:
        for key, (uid, _) in list(_sessions.items()):
            if uid == user_id:
                del _sessions[key]
