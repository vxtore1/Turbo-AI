import time, jwt
from fastapi import Header
from .settings import settings

def sign_token(user_id: str) -> str:
    payload = {"sub": user_id, "iat": int(time.time())}
    return jwt.encode(payload, settings.JWT_SECRET, algorithm="HS256")

async def get_current_user_optional(authorization: str | None = Header(default=None)):
    if not authorization:
        return "anon"
    token = authorization.split("Bearer ")[-1]
    try:
        return jwt.decode(token, settings.JWT_SECRET, algorithms=["HS256"])['sub']
    except Exception:
        return "anon"
