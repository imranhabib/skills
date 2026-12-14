.PHONY: setup seed build dev eval

PORT ?= 8000

setup:
	uv sync
	npm --prefix frontend ci

seed:
	uv run python -m backend.src.ingest.ingest

build:
	npm --prefix frontend run build

dev: seed build
	uv run uvicorn backend.src.main:app --port $(PORT) --reload --reload-dir backend/src

eval:
	uv run python -m evals.run
