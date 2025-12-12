from sqlalchemy.exc import IntegrityError

from app.models.user import User
from app.utils.auth import Hasher


def test_user_creation(db_session):
    u = User(email="user1@example.com", username="user1", hashed_password=Hasher.hash_password("secretpw"))
    db_session.add(u)
    db_session.commit()
    db_session.refresh(u)
    assert u.id is not None
    assert u.email == "user1@example.com"
    assert u.username == "user1"
    assert u.hashed_password is not None


def test_unique_email_constraint(db_session):
    u1 = User(email="dup@example.com", username="u1", hashed_password=Hasher.hash_password("secretpw"))
    db_session.add(u1)
    db_session.commit()
    u2 = User(email="dup@example.com", username="u2", hashed_password=Hasher.hash_password("secretpw2"))
    db_session.add(u2)
    try:
        db_session.commit()
        assert False, "Expected IntegrityError for duplicate email"
    except IntegrityError:
        db_session.rollback()
        assert True

