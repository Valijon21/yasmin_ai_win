import threading
from typing import Callable, Any

def run_in_thread(func: Callable, *args: Any, **kwargs: Any) -> threading.Thread:
    """Runs a function in a background daemon thread to prevent GUI freezing"""
    thread = threading.Thread(target=func, args=args, kwargs=kwargs, daemon=True)
    thread.start()
    return thread
