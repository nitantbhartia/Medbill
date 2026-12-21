"""The site's Jinja templates, callable the old way (name, {"request": ..., ...}) as well as Starlette's (request, name, context).

Starlette 1.x accepts only the second; the routes were written for the first."""

from typing import Any

from fastapi.templating import Jinja2Templates


class Templates(Jinja2Templates):
    def TemplateResponse(self, *args: Any, **kwargs: Any):  # noqa: N802 (Starlette's name)
        if args and isinstance(args[0], str):
            name, rest = args[0], args[1:]
            context = rest[0] if rest else kwargs.pop("context", {})
            if len(rest) > 1:
                kwargs.setdefault("status_code", rest[1])
            request = context.get("request") if context else None
            if request is None:
                raise ValueError(f"Template {name} needs the request in its context")
            return super().TemplateResponse(request, name, context, **kwargs)
        return super().TemplateResponse(*args, **kwargs)
