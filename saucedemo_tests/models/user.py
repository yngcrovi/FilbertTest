"""User entity and predefined test users."""

from dataclasses import dataclass

from saucedemo_tests.config.settings import settings


@dataclass(frozen=True)
class User:
    username: str
    password: str
    is_locked: bool = False
    is_performance_glitch: bool = False


class Users:
    STANDARD = User(username=settings.STANDARD_USERNAME, password=settings.STANDARD_PASSWORD)
    LOCKED_OUT = User(username="locked_out_user", password="secret_sauce", is_locked=True)
    PROBLEM = User(username="problem_user", password="secret_sauce")
    PERFORMANCE_GLITCH = User(username="performance_glitch_user", password="secret_sauce", is_performance_glitch=True)
    ERROR = User(username="error_user", password="secret_sauce")
    VISUAL = User(username="visual_user", password="secret_sauce")
