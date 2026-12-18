"""The models of the Admin API, as TypedDicts, and its client."""

from ._core.clients import AdminClient
from .generated.admin import *
from .generated.admin import __all__ as _models

__all__ = ["AdminClient", *_models]
