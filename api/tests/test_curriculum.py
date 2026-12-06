from collections.abc import Generator

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker
from sqlalchemy.pool import StaticPool

from app.database import Base
from app.main import create_app


@pytest.fixture()
def client() -> Generator[TestClient, None, None]:
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    Base.metadata.create_all(engine)
    test_factory = sessionmaker(bind=engine, autoflush=False, expire_on_commit=False)
    with TestClient(create_app(test_factory)) as test_client:
        yield test_client
    engine.dispose()


def test_health_endpoint(client: TestClient) -> None:
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "service": "ai-tena-api"}


def test_curriculum_returns_seeded_subjects_and_topics(client: TestClient) -> None:
    response = client.get("/api/v1/curriculum")
    payload = response.json()

    assert response.status_code == 200
    assert payload["total_subjects"] >= 15
    assert payload["total_topics"] > payload["total_subjects"]
    assert any(subject["slug"] == "anatomy" for subject in payload["subjects"])


def test_curriculum_search_returns_matching_topics(client: TestClient) -> None:
    response = client.get("/api/v1/curriculum", params={"search": "neuroanatomy"})
    payload = response.json()

    assert response.status_code == 200
    assert payload["total_subjects"] == 1
    assert payload["subjects"][0]["slug"] == "anatomy"
    assert [topic["title"] for topic in payload["subjects"][0]["topics"]] == ["Neuroanatomy"]


def test_curriculum_category_filter(client: TestClient) -> None:
    response = client.get("/api/v1/curriculum", params={"category": "public-health"})
    payload = response.json()

    assert response.status_code == 200
    assert payload["total_subjects"] == 3
    assert {subject["slug"] for subject in payload["subjects"]} == {
        "public-global-health",
        "environmental-occupational-health",
        "health-systems-research",
    }
    assert payload["total_domains"] == 6


def test_curriculum_rejects_oversized_search(client: TestClient) -> None:
    response = client.get("/api/v1/curriculum", params={"search": "x" * 101})
    assert response.status_code == 422
