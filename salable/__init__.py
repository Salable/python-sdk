"""Official Python client for the Salable API.

Choose the API version when you create the client. ``Salable("your-api-key")`` is v1.
Later versions are created from it, for example ``Salable.v2("your-api-key")``.
``API_VERSIONS`` lists the versions in this package.
"""

from __future__ import annotations

from . import _versions
from ._base import DEFAULT_BASE_URL, DEFAULT_TIMEOUT, SalableBase, version
from ._versions import *  # noqa: F403
from ._versions import API_VERSIONS, Salable

__version__ = version()

__all__ = [
    "API_VERSIONS",
    "DEFAULT_BASE_URL",
    "DEFAULT_TIMEOUT",
    "Salable",
    "SalableBase",
    "__version__",
    "version",
    *(name for name in _versions.__all__ if name not in {"API_VERSIONS", "Salable"}),
]
