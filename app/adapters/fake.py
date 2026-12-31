from app.contracts import ChatRequest, Completion


async def complete(request: ChatRequest) -> Completion:
    return Completion(deployment="fake-local", text="Fixture response. No model was called.")


class TimeoutFake:
    """Injectable timeout double that counts calls so tests can detect retries."""

    def __init__(self) -> None:
        self.calls = 0

    async def __call__(self, request: ChatRequest) -> Completion:
        self.calls += 1
        raise TimeoutError
