.PHONY: run lint format test migrate makemigration seed docker-up docker-down

run:
	uv run uvicorn app.main:app --reload

lint:
	uv run ruff check .

format:
	uv run black .

test:
	uv run pytest

migrate:
	uv run alembic upgrade head

makemigration:
	uv run alembic revision --autogenerate -m "$(m)"

seed:
	uv run python -m app.db.seed

docker-up:
	docker compose up --build

docker-down:
	docker compose down
