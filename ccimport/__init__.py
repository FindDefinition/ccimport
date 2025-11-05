from .core import ccimport
from .buildmeta import BuildMeta

try:
    from .__version__ import __version__
except ImportError:
    __version__ = "unknown"

__all__ = ["ccimport", "BuildMeta", "__version__"]
