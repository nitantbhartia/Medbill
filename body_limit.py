"""Stops any request body past a byte limit while it arrives, whatever its headers say.

The middleware in main.py turns away a request whose Content-Length is too big, but a chunked upload has no length,
and the upload routes read pages whole into memory. This counts the bytes as they come in."""

from starlette.exceptions import HTTPException
from starlette.types import ASGIApp, Receive, Scope, Send


class BodyTooLarge(HTTPException):
    """An HTTPException, so FastAPI's body parser passes it on instead of turning it into a 400."""

    def __init__(self):
        super().__init__(413, "That upload is too large. Send fewer or smaller pages.")


class BodySizeLimit:
    def __init__(self, app: ASGIApp, max_bytes: int):
        self.app = app
        self.max_bytes = max_bytes

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return
        received = 0

        async def counted() -> dict:
            nonlocal received
            message = await receive()
            if message["type"] == "http.request":
                received += len(message.get("body", b""))
                if received > self.max_bytes:
                    raise BodyTooLarge()
            return message

        await self.app(scope, counted, send)
