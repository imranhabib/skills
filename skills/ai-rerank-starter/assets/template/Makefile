.PHONY: setup dev eval

PORT ?= 8000

setup:
	uv sync --locked

dev:
	uv run --locked uvicorn app:app --port $(PORT)

eval:
	uv run --locked python eval.py
