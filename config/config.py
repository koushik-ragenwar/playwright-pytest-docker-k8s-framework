# config/config.py

import os
import config.config as Config

class Config:
    """
    Central configuration class.
    Values come from environment variables first,
    falling back to safe defaults for local development.

    Why env variables? Because in Docker/Kubernetes/CI,
    you inject secrets as environment variables — you
    never hardcode passwords in code that goes to GitHub.
    """

    # os.getenv("KEY", "default") reads an environment variable.
    # If it doesn't exist, it uses the default value.
    BASE_URL: str = os.getenv("BASE_URL", "https://opensource-demo.orangehrmlive.com")
    USERNAME: str = os.getenv("APP_USERNAME", "Admin")
    PASSWORD: str = os.getenv("APP_PASSWORD", "admin123")

    # Browser settings
    HEADLESS: bool = os.getenv("HEADLESS", "true").lower() == "true"
    BROWSER: str = os.getenv("BROWSER", "chromium")  # chromium | firefox | webkit
    SLOW_MO: int = int(os.getenv("SLOW_MO", "0"))    # ms delay between actions (useful for debugging)

    # Timeouts (in milliseconds)
    DEFAULT_TIMEOUT: int = int(os.getenv("DEFAULT_TIMEOUT", "30000"))