"""Error mapping in the hand-maintained conversations client.

`src/phonic/conversations/` is in .fernignore, so Fern regeneration doesn't add new error
responses to it. These tests catch the client drifting from the API's documented errors.
"""

import typing

import httpx
import pytest

from phonic import AsyncPhonic, BadRequestError, Phonic, PhonicEnvironment, UnprocessableEntityError
from phonic.core.api_error import ApiError

ENVIRONMENT = PhonicEnvironment(base="https://api.example.test/v1", production="wss://api.example.test")

# (method, kwargs, status the API returns, error the SDK should raise)
CASES: typing.List[typing.Tuple[str, typing.Dict[str, str], int, typing.Type[ApiError]]] = [
    ("get", {}, 400, BadRequestError),
    ("get_analysis", {}, 422, UnprocessableEntityError),
    ("list_extractions", {}, 422, UnprocessableEntityError),
    ("extract_data", {"schema_id": "schema_1"}, 422, UnprocessableEntityError),
    ("list_evaluations", {}, 422, UnprocessableEntityError),
    ("evaluate", {"prompt_id": "prompt_1"}, 422, UnprocessableEntityError),
]


def _respond(status: int) -> typing.Callable[[httpx.Request], httpx.Response]:
    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(status, json={"error": {"message": f"status {status}"}})

    return handler


@pytest.mark.parametrize(("method", "kwargs", "status", "error"), CASES)
def test_sync_conversation_errors(
    method: str, kwargs: typing.Dict[str, str], status: int, error: typing.Type[ApiError]
) -> None:
    client = Phonic(
        api_key="test",
        environment=ENVIRONMENT,
        httpx_client=httpx.Client(transport=httpx.MockTransport(_respond(status))),
    )

    with pytest.raises(error) as excinfo:
        getattr(client.conversations, method)("conv_1", **kwargs)

    assert excinfo.value.status_code == status
    # Code that catches the base ApiError keeps working.
    assert isinstance(excinfo.value, ApiError)


@pytest.mark.parametrize(("method", "kwargs", "status", "error"), CASES)
async def test_async_conversation_errors(
    method: str, kwargs: typing.Dict[str, str], status: int, error: typing.Type[ApiError]
) -> None:
    client = AsyncPhonic(
        api_key="test",
        environment=ENVIRONMENT,
        httpx_client=httpx.AsyncClient(transport=httpx.MockTransport(_respond(status))),
    )

    with pytest.raises(error) as excinfo:
        await getattr(client.conversations, method)("conv_1", **kwargs)

    assert excinfo.value.status_code == status
