"""Site plug-in registry.

Each module in this package is one site. The main app only uses the
functions in this file and never imports a site module directly.
"""

import importlib
import pkgutil

from .base import Chapter, ScrapeError, Series, SitePlugin

_REGISTRY = {}


def _discover():
    for module in pkgutil.iter_modules(__path__):
        if module.name == "base":
            continue
        loaded = importlib.import_module(f"{__name__}.{module.name}")
        plugin = getattr(loaded, "PLUGIN", None)
        if plugin is not None and plugin.code:
            _REGISTRY[plugin.code] = plugin


_discover()
_ORDERED = sorted(_REGISTRY.values(), key=lambda plugin: (plugin.order, plugin.code))


def plugins():
    """All site plug-ins, in source-menu order."""
    return list(_ORDERED)


def codes():
    """Source codes, in source-menu order."""
    return [plugin.code for plugin in _ORDERED]


def get(code):
    """Return the plug-in for a source code, or raise ScrapeError."""
    try:
        return _REGISTRY[code]
    except KeyError:
        raise ScrapeError(f"unknown source: {code}") from None


def is_dynamic(code):
    return get(code).dynamic


__all__ = ["Chapter", "ScrapeError", "Series", "SitePlugin", "plugins", "codes", "get", "is_dynamic"]
