import os

import pytest
from dotenv import load_dotenv

load_dotenv()


@pytest.fixture(scope="session")
def base_url(pytestconfig: pytest.Config) -> str:
    """Resolve base URL with precedence: CLI --base-url > BASE_URL env > pyproject.toml."""
    return (
        pytestconfig.getoption("--base-url")
        or os.getenv("BASE_URL")
        or pytestconfig.getini("base_url")
        or "https://www.saucedemo.com"
    )
