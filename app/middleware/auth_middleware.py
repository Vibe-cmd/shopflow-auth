from fastapi import Header, HTTPException

from app.utils.token import decode_access_token


# Called by shopflow-orders and shopflow-storefront to validate tokens
async def verify_bearer_token(authorization: str = Header(default="")):
    if not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Missing bearer token")
    token = authorization.replace("Bearer ", "", 1)
    payload = decode_access_token(token)
    if not payload:
        raise HTTPException(status_code=401, detail="Invalid token")
    return payload
