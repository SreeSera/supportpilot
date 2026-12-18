import logging
from time import perf_counter
from uuid import uuid4

from fastapi import Request

logger = logging.getLogger("app.request")


async def request_logging_middleware(request: Request, call_next):
    # 1. Token number: reuse the caller's ID if they sent one, else make a short new one
    request_id = request.headers.get("X-Request-ID") or uuid4().hex[:12]

    # 2. Start the timer
    start = perf_counter()

    # 3. Let the request go inside to the route and wait for the response
    response = await call_next(request)

    # 4. Stop the timer, staple the ID to the response, write one log line
    duration_ms = (perf_counter() - start) * 1000
    response.headers["X-Request-ID"] = request_id
    logger.info(
        "%s %s -> %s (%.1f ms) [request_id=%s]",
        request.method,
        request.url.path,
        response.status_code,
        duration_ms,
        request_id,
    )
    return response
