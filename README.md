# Project: gist

## 📄 Description
A base template for Python projects supporting console apps, web APIs (FastAPI + Swagger UI), and Jupyter notebooks.

## 🔧 Features
- Console app using Typer
- Web server with FastAPI
- Automatic API docs (Swagger UI)
- Prometheus metrics
- Rich logging with Loguru
- Jupyter notebooks support
- Native run and Docker support

## 🚀 Getting Started

### Requirements
- Python >= 3.10
- (Optional) Docker and Docker Compose

### Installation
```bash
# Clone the repository
git clone <repo_url>
cd gist

# Install dependencies
pip install .

# (Recommended) Install development dependencies
pip install '.[dev]'
```

### Environment Variables
Add a `.env` file if needed to configure your settings.

## 💪 Usage

### 1. Console Application
```bash
python -m gist.entrypoints.main
# or
cli
```

### 2. Web API (FastAPI)
```bash
# Development server
uvicorn gist.entrypoints.api:app --reload

# Access API documentation:
# Swagger UI: http://localhost:8000/docs
# ReDoc: http://localhost:8000/redoc
```

### 3. Notebooks
```bash
# Launch Jupyter Lab or Notebook
uv run --with jupyter jupyter lab
```

## 🚧 Docker

### Build and Run
```bash
# start api + web
docker compose up api
# start api + web in custom port
HOST_PORT=8090 docker compose up api
# start CONSOLE
docker compose run --rm console ARS
# Stop containers
docker compose down
```

Access:
- Web: `http://localhost:8000/static/index.html`
- API: `http://localhost:8000`
- Swagger: `http://localhost:8000/docs`

## 📈 Project Structure
```
.
├── docker-compose.yml
├── Dockerfile
├── docs/
│   └── index.md
├── Makefile
├── mkdocs.yml
├── notebooks/
│   └── Untitled.ipynb
├── pyproject.toml
├── README.md
├── site/
│   └── ... (generated mkdocs site)
├── src/
│   └── gist/
│       ├── api/
│       │   └── routes.py
│       ├── core/
│       ├── entrypoints/
│       │   └── main.py
│       ├── model/
│       ├── static/
│       │   ├── favicon.ico
│       │   ├── index.html
│       │   └── style.css
│       ├── logger.py
│       ├── main.py
│       └── version.py
├── tests/
│   ├── api/
│   │   └── test_routes.py
│   ├── conftest.py
│   └── test_main.py
└── uv.lock
```

## 🔧 Development

### Run Tests
```bash
uv run pytest
```

### Makefile Commands
```bash
make install          # Install project dependencies
make dev              # Install development dependencies
make test             # Run tests
make lint             # Lint code using Ruff
make format           # Format code using Ruff
make run-api          # Run the FastAPI app locally
make run-console      # Run the console app locally
make docker-up        # Start Docker containers
make docker-down      # Stop Docker containers
make clean            # Clean Python cache files
```

## 🛠️ Configuration
- Configurations are mainly handled in `pyproject.toml`.
- Docker services are defined in `docker-compose.yml`.
- Documentation is configured with `mkdocs.yml`.

## 🔍 References
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Typer Documentation](https://typer.tiangolo.com/)
- [Docker Compose](https://docs.docker.com/compose/)
- [MkDocs Documentation](https://www.mkdocs.org/)

## ✅ TODOs
- [ ] Prepare docker to run nginx and proxy the fastapi

---

