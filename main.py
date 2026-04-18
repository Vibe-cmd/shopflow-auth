from fastapi import FastAPI

from app.routers import auth, health

app = FastAPI(title="ShopFlow Auth Service")

app.include_router(health.router)
app.include_router(auth.router, prefix="/auth", tags=["auth"])


@app.get("/validate")
def validate_root(token: str):
    """Convenience endpoint used by external services for token validation."""
    from app.utils.token import decode_access_token

    payload = decode_access_token(token)
    return {"valid": payload is not None, "payload": payload}
