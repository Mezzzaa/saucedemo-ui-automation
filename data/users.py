from dataclasses import dataclass


@dataclass(frozen=True)
class UserCredentials:
    username: str
    password: str = "secret_sauce"


STANDARD_USER = UserCredentials("standard_user")
LOCKED_OUT_USER = UserCredentials("locked_out_user")
PROBLEM_USER = UserCredentials("problem_user")
PERFORMANCE_GLITCH_USER = UserCredentials("performance_glitch_user")
ERROR_USER = UserCredentials("error_user")
VISUAL_USER = UserCredentials("visual_user")
INVALID_USER = UserCredentials("invalid_user", "wrong_password")
