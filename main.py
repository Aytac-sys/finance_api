import time
from collections.abc import AsyncIterator, Awaitable, Callable
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request, Response

from database import create_table
from routers import records


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    # server acilanda cedvel yaradilir
    await create_table()
    yield


app = FastAPI(title="Finance API", lifespan=lifespan)


@app.middleware("http")
async def log_requests(request: Request, call_next: Callable[[Request], Awaitable[Response]]) -> Response:
    start = time.perf_counter()
    response = await call_next(request)
    duration = time.perf_counter() - start
    print(f"{request.method} {request.url.path} {response.status_code} {duration:.4f}s")
    return response


app.include_router(records.router)
