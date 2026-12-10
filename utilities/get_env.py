import os


def get_env(env_variable: str) -> str:
    """Return env variable or raise error if not set."""
    try:
        return os.environ[env_variable]
    except KeyError:
        raise ValueError(f"environment variable '{env_variable}' is not set")
