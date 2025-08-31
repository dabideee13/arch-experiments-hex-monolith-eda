.PHONY: build build-nc up down logs lint type test fmt pre

build:
	DOCKER_BUILDKIT=1 docker compose build

build-nc:
	DOCKER_BUILDKIT=1 docker compose build --no-cache

up:
	docker compose up -d

up-b:
	DOCKER_BUILDKIT=1 docker compose up -d --build

down:
	docker compose down

down-v:
	docker compose down -v

run:
	make down
	make up-b

run-fresh:
	make down-v
	make build
	make up

logs:
	docker compose logs -f api

lint:
	ruff check .

type:
	mypy app

fmt:
	ruff format .

pre:
	pre-commit install && pre-commit run --all-files

test:
	pytest tests/ --maxfail=1 --disable-warnings -q

ps:
	docker ps