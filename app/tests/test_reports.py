from datetime import datetime, timezone


async def test_summary_report(client, auth_headers):
    create_response = await client.post(
        "/api/v1/workouts/",
        headers=auth_headers,
        json={
            "title": "Leg Day",
            "notes": "Heavy squats",
            "scheduled_at": datetime.now(timezone.utc).isoformat(),
            "items": [
                {
                    "exercise_id": 1,
                    "planned_sets": 5,
                    "planned_reps": 5,
                    "planned_weight": 100,
                    "planned_duration_minutes": 0,
                    "planned_distance_km": 0,
                    "rest_seconds": 120,
                }
            ],
        },
    )
    workout = create_response.json()
    item_id = workout["items"][0]["id"]

    complete_response = await client.post(
        f"/api/v1/workouts/{workout['id']}/complete",
        headers=auth_headers,
        json={
            "notes": "Completed",
            "items": [
                {
                    "item_id": item_id,
                    "completed_sets": 5,
                    "completed_reps": 5,
                    "completed_weight": 105,
                    "completed_duration_minutes": 0,
                    "completed_distance_km": 0,
                    "comments": "Strong session",
                }
            ],
        },
    )
    assert complete_response.status_code == 200

    response = await client.get("/api/v1/reports/summary", headers=auth_headers)
    assert response.status_code == 200
    data = response.json()

    assert "total_completed_workouts" in data
    assert data["total_completed_workouts"] >= 1
