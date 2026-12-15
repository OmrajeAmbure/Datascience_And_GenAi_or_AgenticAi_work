import pytest
from sqlalchemy import text
from models import Todo,User
from fastapi import status
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from routers.auth import bcrypt_context
from database import Base, get_db
from main import app
from routers.auth import get_current_user

SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)

TestingSessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)

Base.metadata.create_all(bind=engine)


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


def override_get_current_user():
    return {"id": 1, "username": "raj", "role": "admin"}


app.dependency_overrides[get_db] = override_get_db
# app.dependency_overrides[get_current_user] = override_get_current_user

client = TestClient(app)

@pytest.fixture
def test_todo():
    db = TestingSessionLocal()
    db.query(Todo).delete(synchronize_session=False)
    db.commit()
    todo = Todo(
        title='Learn to code!',
        description="Need to learn everybody!",
        priority=5,
        completed=False,
        owner_id=1,
    )
    db.add(todo)
    db.commit()
    yield todo
    db.close()
    with engine.connect() as connection:
        connection.execute(text("DELETE FROM todos;"))
        connection.commit()

@pytest.fixture
def test_user():
    db = TestingSessionLocal()

    db.query(User).delete()
    db.commit()

    hashed_password = bcrypt_context.hash("password")

    user = User(
        username="raj",
        email="raj@gmail.com",
        first_name="raj",
        last_name="varma",
        hashed_password=hashed_password,
        role="admin"
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    try:
        yield user
    finally:
        db.close()

        with engine.connect() as connection:
            connection.execute(text("DELETE FROM users;"))
            connection.commit()

@pytest.fixture
def authenticated_client():
    app.dependency_overrides[get_current_user] = override_get_current_user
    yield client
    app.dependency_overrides.pop(get_current_user, None)

def test_return_health_check():
    response = client.get("/healthy")
    assert response.status_code == status.HTTP_200_OK
    assert response.json() == {"Status": "Healthy"}
