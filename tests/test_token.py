from app.utils.token import create_access_token, decode_access_token


def test_create_and_decode_token():
    token = create_access_token("123")
    payload = decode_access_token(token)
    assert payload and payload.get("sub") == "123"
