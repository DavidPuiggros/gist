# ========== DIRECTORIES ==========

SRC = src
TESTS = tests

# ========== FORMAT & LINT ==========

format:
	uv run ruff format $(SRC) $(TESTS)
	uv run ruff check $(SRC) $(TESTS) --fix

lint:
	uv run ruff check $(SRC) $(TESTS)

check: lint

# ========== RUN ==========

run-api:
	uv run uvicorn gist.main:app --reload

run-console:
	uv run cli

run-jupyter:
	uv run --with jupyter jupyter lab

# ========== DOCUMENTATION ==========

docs-serve:
	uv run mkdocs serve

docs-build:
	uv run mkdocs build

docs-deploy:
	uv run mkdocs gh-deploy

# ========== DOCKER ==========

docker-api:
	docker compose up api

docker-console:
	docker compose up console

# ========== NOTEBOOK ==========

notebook:
	uv run jupyter lab

# ========== TESTS ==========

test:
	uv run pytest $(TESTS)

# ========== CLEAN ==========

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
