.PHONY: setup seed build dev eval

PORT ?= 8000

setup:
	uv sync --locked
	npm --prefix frontend ci

seed:
	uv run --locked python -m backend.src.ingest.ingest

build:
	npm --prefix frontend run build

dev: seed build
	uv run --locked uvicorn backend.src.main:app --port $(PORT) --reload --reload-dir backend/src

eval:
	uv run --locked python -m evals.run
