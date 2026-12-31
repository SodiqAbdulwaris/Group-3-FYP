import pytest

from app.adapters.fake import TimeoutFake, complete
from app.contracts import ChatRequest, Message
from app.execution.service import ADAPTERS, handle

pytestmark = pytest.mark.anyio


@pytest.fixture
def anyio_backend():
    return "asyncio"


def request(text: str) -> ChatRequest:
    return ChatRequest(model="auto", messages=(Message(role="user", content=text),))


async def test_fake_is_deterministic_and_does_not_echo_prompt():
    first = await complete(request("private prompt"))
    second = await complete(request("private prompt"))
    assert first == second
    assert first.deployment == "fake-local"
    assert "private prompt" not in first.text


async def test_timeout_double_raises_once_without_retry(monkeypatch):
    timeout = TimeoutFake()
    monkeypatch.setitem(ADAPTERS, "fake-local", timeout)
    with pytest.raises(TimeoutError):
        await handle(request("private prompt"), "req-1")
    assert timeout.calls == 1
