"""The models of the Partners API, as TypedDicts, and its client."""

from ._core.clients import PartnersClient
from .generated.partners import *
from .generated.partners import __all__ as _models

__all__ = ["PartnersClient", *_models]
