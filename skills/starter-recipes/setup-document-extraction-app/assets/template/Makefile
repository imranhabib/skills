.PHONY: setup dev eval

PORT ?= 8000

setup:
	uv sync --locked

dev:
	uv run --locked uvicorn app:app --reload --port $(PORT)

eval:
	uv run --locked python evaluate.py
