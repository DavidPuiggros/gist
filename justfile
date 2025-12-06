# ========== DIRECTORIES ==========
SRC := "src"
TESTS := "tests"


help:
    @just --list

# ========== FORMAT & LINT ==========
format:
    uv run ruff format {{SRC}} {{TESTS}}
    uv run ruff check {{SRC}} {{TESTS}} --fix

_lint:
    uv run ruff check {{SRC}} {{TESTS}}

# ========== RUN ==========
run-api:
    uv run uvicorn gist.main:app --reload

run-console:
    uv run cli

run-jupyter:
    uv run --with jupyterlab jupyter lab


# ========= SYNC / DEPS =========
sync:
    uv sync

sync-dev:
    uv sync --group dev

# ========== TESTS ==========
test:
    uv run -m pytest -q {{TESTS}}

test-cov: sync-dev
    uv run -m pytest {{TESTS}} --cov --cov-report=xml


# ========== CLEAN ==========
clean:
    find . -type d -name "__pycache__" -exec rm -rf {} +
    find . -type f -name "*.pyc" -delete
    rm -rf .pytest_cache .ruff_cache .mypy_cache .coverage coverage.xml htmlcov
