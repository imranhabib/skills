.PHONY: setup dev eval

PORT ?= 8000

setup:
	uv sync

dev:
	uv run uvicorn app:app --port $(PORT)

eval:
	uv run python eval.py
