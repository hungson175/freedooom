import pytest
from sqlalchemy import text


async def test_health_returns_200(client):
    response = await client.get("/")
    assert response.status_code == 200


async def test_health_response_fields(client):
    response = await client.get("/")
    data = response.json()
    assert data["app"] == "freedooom"
    assert data["version"] == "0.1.0"
    assert data["status"] == "healthy"


async def test_tables_exist(db_session):
    result = await db_session.execute(
        text("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name")
    )
    table_names = [row[0] for row in result.fetchall()]
    assert "projects" in table_names
    assert "reviews" in table_names
