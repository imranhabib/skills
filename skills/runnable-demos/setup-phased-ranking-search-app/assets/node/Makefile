.PHONY: setup seed build dev eval

setup:
	npm ci
	npm --prefix frontend ci

seed:
	npm run seed

build:
	npm --prefix frontend run build

dev: seed build
	npm run dev

eval:
	npm run eval
