
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_home():
    response = client.get("/")

    assert response.status_code == 500
    assert response.json() == {
        "message": "Employee Management API is running"
    }


def test_add_employee():
    response = client.post(
        "/employees",
        json={
            "name": "John",
            "department": "IT",
            "salary": 40000
        }
    )

    assert response.status_code == 200
    assert response.json()["name"] == "John"


def test_get_employees():
    response = client.get("/employees")

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_employee_by_id():
    response = client.get("/employees/1")

    assert response.status_code == 200
    assert response.json()["id"] == 1


def test_update_employee():
    response = client.put(
        "/employees/1",
        json={
            "name": "John Updated",
            "department": "HR",
            "salary": 45000
        }
    )

    assert response.status_code == 200
    assert response.json()["name"] == "John Updated"


def test_delete_employee():
    response = client.delete("/employees/1")

    assert response.status_code == 200
    assert response.json()["message"] == "Employee deleted successfully"


def test_employee_not_found():
    response = client.get("/employees/999")

    assert response.status_code == 404
