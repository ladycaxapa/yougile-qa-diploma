import os


def _load_env(filepath: str = ".env") -> None:
    if not os.path.exists(filepath):
        return
    with open(filepath, encoding="utf-8") as file:
        for line in file:
            clean_line = line.strip()
            if (
                clean_line
                and not clean_line.startswith("#")
                and "=" in clean_line
            ):
                key, value = clean_line.split("=", 1)
                os.environ.setdefault(key.strip(), value.strip())


_load_env()


class Settings:
    BASE_URL: str = os.getenv("YOUGILE_BASE_URL", "https://yougile.com")
    API_URL: str = os.getenv("YOUGILE_API_URL", "https://yougile.com/api-v2")
    EMAIL: str = os.getenv("YOUGILE_EMAIL", "")
    PASSWORD: str = os.getenv("YOUGILE_PASSWORD", "")
    TIMEOUT: int = 30
