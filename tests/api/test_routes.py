from datetime import datetime
from http import HTTPStatus

import pytest
from httpx import AsyncClient


async def test_now(client: AsyncClient) -> None:
    """Test now endpoint returns correct formatting."""
    response = await client.get("/now")
    assert response.status_code == HTTPStatus.OK
    # Intenta parsejar la resposta com ISO 8601
    try:
        _ = datetime.fromisoformat(response.text.strip('"'))
    except ValueError:
        pytest.fail("La resposta no és un datetime ISO 8601 vàlid")
