import os
from dataclasses import dataclass, field

from dotenv import load_dotenv


@dataclass(frozen=True)
class Settings:
    base_url: str
    auth_username: str = field(repr=False)
    auth_password: str = field(repr=False)


def _require(name: str) -> str:
    value = os.getenv(name)
    if not value:
        raise RuntimeError(f"Missing environment variable: {name}")
    return value


def load_settings() -> Settings:
    load_dotenv()
    return Settings(
        base_url=_require("BASE_URL"),
        auth_username=_require("AUTH_USERNAME"),
        auth_password=_require("AUTH_PASSWORD"),
    )
