import pytest


@pytest.fixture
async def project_id(client):
    """Create a project and return its ID for review tests."""
    response = await client.post("/projects", json={"name": "Review Test Project"})
    return response.json()["id"]


async def test_create_review_returns_201(client, project_id):
    response = await client.post(
        f"/projects/{project_id}/reviews",
        json={"content": "Great code!"},
    )
    assert response.status_code == 201


async def test_create_review_returns_review_with_all_fields(client, project_id):
    response = await client.post(
        f"/projects/{project_id}/reviews",
        json={"reviewer_name": "Alice", "content": "Looks good", "rating": 5},
    )
    data = response.json()
    assert data["id"] is not None
    assert data["project_id"] == project_id
    assert data["reviewer_name"] == "Alice"
    assert data["content"] == "Looks good"
    assert data["rating"] == 5
    assert "created_at" in data


async def test_create_review_without_content_returns_422(client, project_id):
    response = await client.post(
        f"/projects/{project_id}/reviews",
        json={"reviewer_name": "Bob"},
    )
    assert response.status_code == 422


async def test_create_review_with_empty_content_returns_422(client, project_id):
    response = await client.post(
        f"/projects/{project_id}/reviews",
        json={"content": ""},
    )
    assert response.status_code == 422


async def test_create_review_with_invalid_rating_returns_422(client, project_id):
    response = await client.post(
        f"/projects/{project_id}/reviews",
        json={"content": "test", "rating": 6},
    )
    assert response.status_code == 422

    response = await client.post(
        f"/projects/{project_id}/reviews",
        json={"content": "test", "rating": 0},
    )
    assert response.status_code == 422


async def test_create_review_nonexistent_project_returns_404(client):
    response = await client.post(
        "/projects/9999/reviews",
        json={"content": "test"},
    )
    assert response.status_code == 404


async def test_list_reviews_returns_200(client, project_id):
    response = await client.get(f"/projects/{project_id}/reviews")
    assert response.status_code == 200


async def test_list_reviews_empty_for_project_with_no_reviews(client, project_id):
    response = await client.get(f"/projects/{project_id}/reviews")
    assert response.json() == []


async def test_list_reviews_nonexistent_project_returns_404(client):
    response = await client.get("/projects/9999/reviews")
    assert response.status_code == 404


async def test_list_reviews_returns_reviews_for_project(client, project_id):
    await client.post(
        f"/projects/{project_id}/reviews",
        json={"content": "Review 1"},
    )
    await client.post(
        f"/projects/{project_id}/reviews",
        json={"content": "Review 2"},
    )
    response = await client.get(f"/projects/{project_id}/reviews")
    data = response.json()
    assert len(data) == 2


async def test_reviews_scoped_to_project(client):
    r1 = await client.post("/projects", json={"name": "Project A"})
    r2 = await client.post("/projects", json={"name": "Project B"})
    pid_a = r1.json()["id"]
    pid_b = r2.json()["id"]

    await client.post(f"/projects/{pid_a}/reviews", json={"content": "For A"})
    await client.post(f"/projects/{pid_b}/reviews", json={"content": "For B"})

    reviews_a = (await client.get(f"/projects/{pid_a}/reviews")).json()
    reviews_b = (await client.get(f"/projects/{pid_b}/reviews")).json()

    assert len(reviews_a) == 1
    assert reviews_a[0]["content"] == "For A"
    assert len(reviews_b) == 1
    assert reviews_b[0]["content"] == "For B"


async def test_rating_optional_creates_review(client, project_id):
    response = await client.post(
        f"/projects/{project_id}/reviews",
        json={"content": "No rating"},
    )
    data = response.json()
    assert response.status_code == 201
    assert data["rating"] is None


async def test_review_response_includes_all_fields(client, project_id):
    response = await client.post(
        f"/projects/{project_id}/reviews",
        json={"reviewer_name": "X", "content": "Y", "rating": 3},
    )
    data = response.json()
    assert set(data.keys()) == {"id", "project_id", "reviewer_name", "content", "rating", "created_at"}
