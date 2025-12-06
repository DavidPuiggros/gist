from http import HTTPStatus

from httpx import AsyncClient


async def test_root(client: AsyncClient) -> None:
    """Test root endpoint redirects to /static/index.html."""
    response = await client.get("/", follow_redirects=False)
    assert response.status_code == HTTPStatus.TEMPORARY_REDIRECT
    assert response.headers["location"] == "/static/index.html"


async def test_root_static(client: AsyncClient) -> None:
    """Test /static/index.html is served correctly."""
    response = await client.get("/static/index.html")
    assert response.status_code == HTTPStatus.OK
    assert "text/html" in response.headers["content-type"]
    assert "<!DOCTYPE html>" in response.text


async def test_static_known_file(client: AsyncClient) -> None:
    """Test root endpoint returns HTML."""
    response = await client.get("/static/style.css")
    assert response.status_code == HTTPStatus.OK
    response = await client.get("/static/favicon.ico")
    assert response.status_code == HTTPStatus.OK
    response = await client.get("/favicon.ico")
    assert response.status_code == HTTPStatus.OK
    response = await client.get("/style.css")
    assert response.status_code == HTTPStatus.NOT_FOUND


async def test_health(client: AsyncClient) -> None:
    """Test health check endpoint."""
    response = await client.get("/health")
    assert response.status_code == HTTPStatus.OK


async def test_version(client: AsyncClient) -> None:
    """Test version endpoint returns a string."""
    response = await client.get("/version")
    assert response.status_code == HTTPStatus.OK
    data = response.json()
    assert "version" in data
    assert isinstance(data["version"], str)


async def test_metrics(client: AsyncClient) -> None:
    """Test Prometheus metrics endpoint."""
    response = await client.get("/metrics")
    assert response.status_code == HTTPStatus.OK
    assert "text/plain" in response.headers["content-type"]
    assert "# HELP" in response.text
