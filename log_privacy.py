"""Keep private links out of the access log: whoever reads the log must not be able to open a patient's report."""

import logging
import re

SECRET = re.compile(r"(/(?:my-report|appeals/open|appeals/unsubscribe|unsubscribe|share|fax/status/[^/ ]+)/)[^/ ?]+|([?&](?:token|session_id|key|code)=)[^& ]+")


def redact(path: str) -> str:
    return SECRET.sub(lambda m: (m[1] or m[2]) + "[hidden]", path)


class RedactPrivateLinks(logging.Filter):
    def filter(self, record: logging.LogRecord) -> bool:
        if isinstance(record.args, tuple):
            record.args = tuple(redact(a) if isinstance(a, str) and a.startswith("/") else a for a in record.args)
        return True


def install() -> None:
    logger = logging.getLogger("uvicorn.access")
    if not any(isinstance(f, RedactPrivateLinks) for f in logger.filters):
        logger.addFilter(RedactPrivateLinks())
