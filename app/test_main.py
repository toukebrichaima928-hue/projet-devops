import pytest
from main import app, local_tasks


@pytest.fixture
def client():
    app.config["TESTING"] = True
    local_tasks.clear()
    with app.test_client() as client:
        yield client


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


def test_index_page(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"DevOps To-Do List" in response.data


def test_add_and_delete_task(client):
    # Test adding a task
    response = client.post("/add", data={"task": "Test Docker"}, follow_redirects=True)
    assert response.status_code == 200
    assert b"Test Docker" in response.data

    # Test deleting the task
    response = client.post("/delete", data={"task": "Test Docker"}, follow_redirects=True)
    assert response.status_code == 200
    assert b"Test Docker" not in response.data