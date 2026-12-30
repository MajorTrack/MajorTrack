# SPDX-FileCopyrightText: 2026 Jonas I. Liechti <j-i-l@t4d.ch>
#
# SPDX-License-Identifier: MIT

import logging

_LOGGER_NAME = 'majortrack'
_DEFAULT_FORMAT = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
_LOG_LEVELS = {
        'DEBUG': logging.DEBUG,
        'INFO': logging.INFO,
        'WARNING': logging.WARNING,
        'ERROR': logging.ERROR,
        'CRITICAL': logging.CRITICAL,
        }

logger = logging.getLogger(_LOGGER_NAME)
_handler = None


def get_logger():
    """Return the package-wide ``majortrack`` logger."""
    return logger


def _resolve_level(level):
    if isinstance(level, int):
        return level
    if isinstance(level, str):
        resolved = _LOG_LEVELS.get(level.upper())
        if resolved is not None:
            return resolved
    raise ValueError(
            "Invalid log level: {!r}. Choose from {}.".format(
                level, list(_LOG_LEVELS)
                )
            )


def configure_logging(level='WARNING', stream=None, fmt=_DEFAULT_FORMAT):
    """
    Explicitly configure logging for :mod:`majortrack`.

    This function is never called on import. Call it if you want
    ``majortrack`` to attach and manage its own console handler.
    Otherwise, configure logging through the standard :mod:`logging` API.

    Parameters
    ----------
    level: str, int (default='WARNING')
      Log level name or numeric level.
    stream: file-like (default=None)
      Stream passed to :class:`logging.StreamHandler`. ``None`` uses stderr.
    fmt: str (default='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
      Formatter string for the handler.

    Returns
    -------
    logger: logging.Logger
      The configured ``majortrack`` logger.
    """
    global _handler
    resolved_level = _resolve_level(level)
    logger.setLevel(resolved_level)
    if _handler is None:
        _handler = logging.StreamHandler(stream)
        logger.addHandler(_handler)
        logger.propagate = False
    elif stream is not None and _handler.stream is not stream:
        _handler.setStream(stream)
    _handler.setLevel(resolved_level)
    _handler.setFormatter(logging.Formatter(fmt))
    return logger
