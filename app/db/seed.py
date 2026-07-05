import asyncio
from sqlalchemy import select

from app.db.session import AsyncSessionLocal
from app.models.exercise import Exercise

EXERCISES = [
    {
        "name": "Bench Press",
        "description": "Compound chest exercise",
        "category": "strength",
        "muscle_group": "chest",
    },
    {
        "name": "Squat",
        "description": "Compound lower body exercise",
        "category": "strength",
        "muscle_group": "legs",
    },
    {
        "name": "Deadlift",
        "description": "Posterior chain strength exercise",
        "category": "strength",
        "muscle_group": "back",
    },
    {
        "name": "Running",
        "description": "Cardio endurance exercise",
        "category": "cardio",
        "muscle_group": "legs",
    },
    {
        "name": "Cycling",
        "description": "Cardio lower body endurance exercise",
        "category": "cardio",
        "muscle_group": "legs",
    },
    {
        "name": "Plank",
        "description": "Core stability exercise",
        "category": "strength",
        "muscle_group": "core",
    },
    {
        "name": "Hamstring Stretch",
        "description": "Flexibility exercise for hamstrings",
        "category": "flexibility",
        "muscle_group": "legs",
    },
]


async def seed() -> None:
    async with AsyncSessionLocal() as db:
        try:
            async with db.begin():

                result = await db.execute(select(Exercise.name))

                existing_names = set(result.scalars().all())

                new_exercises = [
                    Exercise(**item)
                    for item in EXERCISES
                    if item["name"] not in existing_names
                ]

                if new_exercises:
                    db.add_all(new_exercises)

            print(f"Seed completed. Added {len(new_exercises)} exercises.")

        except Exception:
            await db.rollback()
            raise


if __name__ == "__main__":
    asyncio.run(seed())
