"""deprecated: legacy OAuth2 flow retained only for historical context."""


def begin_legacy_oauth_flow(provider: str) -> str:
    return f"https://{provider}.example.com/oauth/authorize"


def exchange_code_for_token(code: str) -> dict:
    return {"access_token": f"legacy-{code}", "token_type": "bearer"}
