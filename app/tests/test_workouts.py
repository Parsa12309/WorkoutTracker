from datetime import datetime, timezone


async def test_create_workout(client, auth_headers):
    response = await client.post(
        "/api/v1/workouts/",
        headers=auth_headers,
        json={
            "title": "Push Day",
            "notes": "Chest day",
            "scheduled_at": datetime.now(timezone.utc).isoformat(),
            "items": [
                {
                    "exercise_id": 1,
                    "planned_sets": 4,
                    "planned_reps": 10,
                    "planned_weight": 60,
                    "planned_duration_minutes": 0,
                    "planned_distance_km": 0,
                    "rest_seconds": 90,
                }
            ],
        },
    )
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Push Day"
    assert len(data["items"]) == 1


async def test_list_workouts(client, auth_headers):
    response = await client.get("/api/v1/workouts/", headers=auth_headers)
    assert response.status_code == 200
    payload = response.json()
    assert "items" in payload
    assert "meta" in payload
