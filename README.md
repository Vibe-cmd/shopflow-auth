# shopflow-auth

Authentication service for ShopFlow built with FastAPI.

## Responsibilities
- Register and login users
- Issue and refresh JWT tokens
- Validate bearer tokens

## Run
```bash
uvicorn main:app --reload --port 8000
```

## Notes
- This service is consumed by `shopflow-orders` and `shopflow-storefront`.
