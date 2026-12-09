"""Bidirectional text for RTL locales (Hebrew)."""
from __future__ import annotations

from bidi.algorithm import get_display

RTL_LOCALES = frozenset({"he"})


def visual_text(text: str, locale: str) -> str:
    if locale not in RTL_LOCALES:
        return text
    # RTL paragraph: numbers/Latin stay readable with Hebrew.
    return get_display(text, base_dir="R")