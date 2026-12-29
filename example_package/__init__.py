from .version import __version__

__all__ = ["__version__", "greeting"]


def greeting(name: str) -> str:
    """Return a greeting for the supplied name."""
    name = name.strip()
    if not name:
        raise ValueError("Please supply a non-empty name.")
    return f"Hello, {name}!"
