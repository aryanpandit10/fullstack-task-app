def test_health_check(client):
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_user_registration(client):
    response = client.post(
        "/api/v1/auth/register",
        json={
            "name": "Aryan Test",
            "email": "pytestuser@example.com",
            "password": "StrongPassword@123",
        },
    )
    assert response.status_code == 201
    data = response.json()
    assert data["email"] == "pytestuser@example.com"
    assert data["name"] == "Aryan Test"
    assert data["role"] == "user"


def test_duplicate_user_registration(client):
    response = client.post(
        "/api/v1/auth/register",
        json={
            "name": "Duplicate User",
            "email": "pytestuser@example.com",
            "password": "StrongPassword@123",
        },
    )
    assert response.status_code == 400
    assert "already exists" in response.json()["detail"]


def test_user_login(client):
    response = client.post(
        "/api/v1/auth/login",
        json={
            "email": "pytestuser@example.com",
            "password": "StrongPassword@123",
        },
    )
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert "refresh_token" in data
    assert data["token_type"] == "bearer"


def test_forgot_and_reset_password_with_otp(client, db):
    from app.models.user import User

    # 1. Request OTP
    forgot_res = client.post(
        "/api/v1/auth/forgot-password",
        json={"email": "pytestuser@example.com"},
    )
    assert forgot_res.status_code == 200

    # 2. Extract OTP from database
    user = db.query(User).filter(User.email == "pytestuser@example.com").first()
    otp_code = user.reset_token
    assert otp_code is not None

    # 3. Reset password using OTP
    reset_res = client.post(
        "/api/v1/auth/reset-password",
        json={
            "email": "pytestuser@example.com",
            "otp": otp_code,
            "new_password": "NewUpdatedPassword@456",
        },
    )
    assert reset_res.status_code == 200

    # 4. Login with newly set password
    new_login_res = client.post(
        "/api/v1/auth/login",
        json={
            "email": "pytestuser@example.com",
            "password": "NewUpdatedPassword@456",
        },
    )
    assert new_login_res.status_code == 200
    assert "access_token" in new_login_res.json()


def test_task_lifecycle(client):
    # 1. Login to retrieve bearer token
    login_res = client.post(
        "/api/v1/auth/login",
        json={
            "email": "pytestuser@example.com",
            "password": "NewUpdatedPassword@456",
        },
    )
    token = login_res.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    # 2. Create Task
    task_payload = {
        "title": "Automated Testing Suite",
        "description": "Verify CRUD with Pytest",
        "status": "todo",
        "priority": "high",
        "category": "Testing",
    }
    create_res = client.post("/api/v1/items/", json=task_payload, headers=headers)
    assert create_res.status_code == 201
    task_id = create_res.json()["id"]

    # 3. Read Task
    get_res = client.get(f"/api/v1/items/{task_id}", headers=headers)
    assert get_res.status_code == 200
    assert get_res.json()["title"] == "Automated Testing Suite"

    # 4. Update Task
    update_res = client.put(
        f"/api/v1/items/{task_id}",
        json={"status": "completed"},
        headers=headers,
    )
    assert update_res.status_code == 200
    assert update_res.json()["status"] == "completed"

    # 5. Delete Task
    delete_res = client.delete(f"/api/v1/items/{task_id}", headers=headers)
    assert delete_res.status_code == 204