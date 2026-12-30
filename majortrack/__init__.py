# SPDX-FileCopyrightText: 2026 Jonas I. Liechti <j-i-l@t4d.ch>
#
# SPDX-License-Identifier: MIT
r"""
This python package implements the evolutionary clustering algorithm
presented in the paper by :cite:`liechti2019time`.

.. bibliography:: ../references.bib
"""


from .logger import configure_logging, get_logger
from .tracker import MajorTrack
