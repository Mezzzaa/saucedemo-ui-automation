import os
from dataclasses import dataclass, field

from dotenv import load_dotenv

# Load .env here, because this module is imported before conftest.py calls load_dotenv().
load_dotenv()


def _sauce_password() -> str:
    """Read the shared SauceDemo password from the SAUCE_PASSWORD environment variable."""
    password = os.getenv("SAUCE_PASSWORD")
    if not password:
        raise RuntimeError(
            "SAUCE_PASSWORD is not set. Copy .env.example to .env and fill it in, "
            "or add it as a GitHub Actions secret."
        )
    return password


@dataclass(frozen=True)
class UserCredentials:
    username: str
    password: str = field(default_factory=_sauce_password)


STANDARD_USER = UserCredentials("standard_user")
LOCKED_OUT_USER = UserCredentials("locked_out_user")
PROBLEM_USER = UserCredentials("problem_user")
PERFORMANCE_GLITCH_USER = UserCredentials("performance_glitch_user")
ERROR_USER = UserCredentials("error_user")
VISUAL_USER = UserCredentials("visual_user")
INVALID_USER = UserCredentials("invalid_user", "wrong_password")
