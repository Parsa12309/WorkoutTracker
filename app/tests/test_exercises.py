async def test_list_exercises(client, auth_headers):
    response = await client.get("/api/v1/exercises/", headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert len(data) >= 1
