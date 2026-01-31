import pytest


async def test_create_project_returns_201(client):
    response = await client.post("/projects", json={"name": "My Project"})
    assert response.status_code == 201


async def test_create_project_returns_project_with_id(client):
    response = await client.post(
        "/projects",
        json={"name": "Test", "description": "A test project", "repository_url": "https://github.com/test"},
    )
    data = response.json()
    assert data["id"] is not None
    assert data["name"] == "Test"
    assert data["description"] == "A test project"
    assert data["repository_url"] == "https://github.com/test"
    assert "created_at" in data


async def test_create_project_without_name_returns_422(client):
    response = await client.post("/projects", json={})
    assert response.status_code == 422


async def test_create_project_with_empty_name_returns_422(client):
    response = await client.post("/projects", json={"name": ""})
    assert response.status_code == 422


async def test_list_projects_returns_200(client):
    response = await client.get("/projects")
    assert response.status_code == 200


async def test_list_projects_returns_empty_list(client):
    response = await client.get("/projects")
    assert response.json() == []


async def test_list_projects_after_create(client):
    await client.post("/projects", json={"name": "Project A"})
    await client.post("/projects", json={"name": "Project B"})
    response = await client.get("/projects")
    data = response.json()
    assert len(data) == 2
    names = [p["name"] for p in data]
    assert "Project A" in names
    assert "Project B" in names


async def test_project_response_includes_all_fields(client):
    response = await client.post(
        "/projects",
        json={"name": "Full", "description": "desc", "repository_url": "https://repo"},
    )
    data = response.json()
    assert set(data.keys()) == {"id", "name", "description", "repository_url", "created_at"}
