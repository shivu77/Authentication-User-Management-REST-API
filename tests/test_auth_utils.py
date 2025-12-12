import time
from datetime import timedelta
import jwt

from app.utils.auth import Hasher, create_access_token, verify_token


def test_hash_password_is_not_plain():
    plain = "mypassword"
    hashed = Hasher.hash_password(plain)
    assert hashed != plain


def test_verify_password_correct():
    plain = "mypassword"
    hashed = Hasher.hash_password(plain)
    assert Hasher.verify_password(plain, hashed) is True


def test_verify_password_wrong():
    plain = "mypassword"
    hashed = Hasher.hash_password(plain)
    assert Hasher.verify_password("wrongpass", hashed) is False


def test_create_access_token_returns_string():
    token = create_access_token({"id": 1})
    assert isinstance(token, str)


def test_verify_token_returns_payload():
    data = {"id": 42}
    token = create_access_token(data, expires_delta=timedelta(minutes=1))
    payload = verify_token(token)
    assert payload.get("id") == 42


def test_token_expiration():
    token = create_access_token({"id": 1}, expires_delta=timedelta(seconds=1))
    time.sleep(2)
    try:
        verify_token(token)
        assert False, "Expected token to be expired"
    except jwt.ExpiredSignatureError:
        assert True

