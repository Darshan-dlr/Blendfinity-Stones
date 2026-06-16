"""
Widget registry — maps stone identifier strings to callable functions.

Usage:
    @widget_register("my_function")
    def my_handler(context):
        ...
"""

WIDGET_REGISTRY: dict = {}


def widget_register(name: str):
    """Decorator that registers a stone handler function by name."""
    def decorator(func):
        WIDGET_REGISTRY[name] = func
        return func
    return decorator