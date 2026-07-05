async def test_signup(client):
    response = await client.post(
        "/api/v1/auth/signup",
        json={
            "email": "john@example.com",
            "full_name": "John Doe",
            "password": "securepass",
        },
    )
    assert response.status_code == 200
    assert response.json()["email"] == "john@example.com"


async def test_login(client):
    await client.post(
        "/api/v1/auth/signup",
        json={
            "email": "jane@example.com",
            "full_name": "Jane Doe",
            "password": "securepass",
        },
    )
    response = await client.post(
        "/api/v1/auth/login",
        data={"username": "jane@example.com", "password": "securepass"},
    )
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert "refresh_token" in data
    assert data.get("token_type") == "bearer"
