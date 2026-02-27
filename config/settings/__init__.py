import os

env_setting = os.getenv("DJANGO_ENV", "development").lower()

if env_setting == "production":
    from .production import *  # noqa: F401,F403
else:
    from .development import *  # noqa: F401,F403

