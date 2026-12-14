"""Local development settings."""

from .base import *  # noqa: F403
from .base import env

DEBUG = True
# ".localhost" also matches bank.localhost and leasing.localhost.
ALLOWED_HOSTS = env.list(
    "DJANGO_ALLOWED_HOSTS", default=[".localhost", "127.0.0.1", "[::1]"]
)
