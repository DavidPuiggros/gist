from collections.abc import AsyncGenerator

import pytest
from asgi_lifespan import LifespanManager
from httpx import ASGITransport, AsyncClient

from gist.main import app


@pytest.fixture
async def client() -> AsyncGenerator[AsyncClient, None]:
    """Fixture that returns an AsyncClient with lifespan managed manually."""
    async with (
        LifespanManager(app),
        AsyncClient(
            transport=ASGITransport(app=app),
            base_url="http://test",
        ) as ac,
    ):
        yield ac
