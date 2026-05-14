from os import getenv

from dotenv import load_dotenv, find_dotenv

load_dotenv(find_dotenv())


def getenv_or_error(name: str, default: str | None = None):
    value = getenv(name)

    if value:
        return value
    elif default:
        return default
    else:
        raise EnvironmentError(f"{name} must to be set in environment")


def getenv_list_or_error(name: str, default: list[str] | None = None, separator: str = ",") -> list[str]:
    value = getenv(name)

    if value and value.strip():
        return [item.strip() for item in value.split(separator) if item.strip()]

    if default is not None:
        return default

    raise EnvironmentError(f"{name} list must be set in environment")


class Settings:
    def __init__(self):
        self.BOT_TOKEN = getenv_or_error("BOT_TOKEN")
        self.REDIS_URL = getenv_or_error("REDIS_URL")
        self.LOGGING_LEVEL = getenv_or_error("LOGGING_LEVEL", "INFO")

        self.TARGET_GROUP_ID = getenv_or_error("TARGET_GROUP_ID")
        self.CORS_ORIGINS = getenv_list_or_error("CORS_ORIGINS", default=[])


settings = Settings()
