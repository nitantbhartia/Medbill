"""Answer HEAD requests for public pages.

FastAPI's GET routes reply 405 to HEAD, which link checkers and some crawlers read as a broken page."""

PRIVATE = ("/api", "/ops", "/results", "/confirm", "/my-", "/advocacy")  # nothing here should be probed, and some GETs act


class HeadRequests:
    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        if scope["type"] != "http" or scope["method"] != "HEAD" or scope["path"].startswith(PRIVATE):
            return await self.app(scope, receive, send)

        async def without_body(message):
            await send({**message, "body": b""} if message["type"] == "http.response.body" else message)
        await self.app({**scope, "method": "GET"}, receive, without_body)
