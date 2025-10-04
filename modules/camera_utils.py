import modules.globals


def get_camera_index(default: int = 0) -> int:
    """Return the configured camera index if available, otherwise default."""
    try:
        return int(getattr(modules.globals, 'camera_index', default))
    except Exception:
        return default
