import os

from fastapi import Header, HTTPException

API_TOKEN = os.getenv("API_TOKEN", "secret-token-123")


async def check_token(x_token: str | None = Header(default=None)) -> None:
    if x_token != API_TOKEN:
        raise HTTPException(status_code=401, detail="Token is missing or wrong")
