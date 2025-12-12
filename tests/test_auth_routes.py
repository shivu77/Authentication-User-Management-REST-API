from app.utils.auth import Hasher
from app.models.user import User


def test_signup_success(client, test_user_data):
    res = client.post("/auth/signup", json=test_user_data)
    assert res.status_code == 200
    data = res.json()
    assert data["email"] == test_user_data["email"]
    assert data["username"] == test_user_data["username"]
    assert "id" in data
    assert "created_at" in data


def test_signup_duplicate_email(client, test_user_data):
    client.post("/auth/signup", json=test_user_data)
    res = client.post("/auth/signup", json=test_user_data)
    assert res.status_code == 400
    assert res.json()["detail"] == "Email already registered"


def test_signup_weak_password(client):
    payload = {"email": "weak@example.com", "username": "weakuser", "password": "123"}
    res = client.post("/auth/signup", json=payload)
    assert res.status_code == 422


def test_login_valid_credentials(client, test_user_data):
    client.post("/auth/signup", json=test_user_data)
    res = client.post("/auth/login", json={"email": test_user_data["email"], "password": test_user_data["password"]})
    assert res.status_code == 200
    data = res.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"


def test_login_wrong_password(client, test_user_data):
    client.post("/auth/signup", json=test_user_data)
    res = client.post("/auth/login", json={"email": test_user_data["email"], "password": "wrong"})
    assert res.status_code == 401
    assert res.json()["detail"] == "Invalid credentials"


def test_login_nonexistent_email(client):
    res = client.post("/auth/login", json={"email": "nope@example.com", "password": "whatever"})
    assert res.status_code == 404
    assert res.json()["detail"] == "User not found"


def test_verify_token_valid(client, test_user_data):
    client.post("/auth/signup", json=test_user_data)
    login = client.post("/auth/login", json={"email": test_user_data["email"], "password": test_user_data["password"]})
    token = login.json()["access_token"]
    res = client.get("/auth/verify-token", headers={"Authorization": f"Bearer {token}"})
    assert res.status_code == 200
    assert res.json()["valid"] is True
    assert isinstance(res.json()["user_id"], int)


def test_verify_token_invalid(client):
    res = client.get("/auth/verify-token", headers={"Authorization": "Bearer invalidtoken"})
    assert res.status_code == 401


def test_profile_requires_token(client):
    res = client.get("/auth/profile")
    assert res.status_code == 401


def test_profile_returns_data(client, test_user_data):
    client.post("/auth/signup", json=test_user_data)
    login = client.post("/auth/login", json={"email": test_user_data["email"], "password": test_user_data["password"]})
    token = login.json()["access_token"]
    res = client.get("/auth/profile", headers={"Authorization": f"Bearer {token}"})
    assert res.status_code == 200
    data = res.json()
    assert data["email"] == test_user_data["email"]
    assert data["username"] == test_user_data["username"]


def test_profile_update_username_password(client, db_session, test_user_data):
    client.post("/auth/signup", json=test_user_data)
    # fetch current user and hashed password
    user = db_session.query(User).filter(User.email == test_user_data["email"]).first()
    old_hash = user.hashed_password
    login = client.post("/auth/login", json={"email": test_user_data["email"], "password": test_user_data["password"]})
    token = login.json()["access_token"]
    res = client.put(
        "/auth/profile",
        json={"username": "alice_new", "password": "n3wpassw0rd"},
        headers={"Authorization": f"Bearer {token}"},
    )
    assert res.status_code == 200
    data = res.json()
    assert data["username"] == "alice_new"
    # Verify password was re-hashed
    updated = db_session.query(User).filter(User.email == test_user_data["email"]).first()
    assert updated.hashed_password != old_hash
    assert Hasher.verify_password("n3wpassw0rd", updated.hashed_password) is True


def test_profile_update_email_uniqueness(client, db_session, test_user_data):
    # create primary user via signup
    client.post("/auth/signup", json=test_user_data)
    # create another user directly
    other = User(email="bob@example.com", username="bob", hashed_password=Hasher.hash_password("bobspass"))
    db_session.add(other)
    db_session.commit()
    login = client.post("/auth/login", json={"email": test_user_data["email"], "password": test_user_data["password"]})
    token = login.json()["access_token"]
    res = client.put(
        "/auth/profile",
        json={"email": "bob@example.com"},
        headers={"Authorization": f"Bearer {token}"},
    )
    assert res.status_code == 400
    assert res.json()["detail"] == "Email already in use"

