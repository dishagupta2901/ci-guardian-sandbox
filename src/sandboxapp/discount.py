"""Discount helper. NOTE: introduced for the ci-guardian review_pr.sh demo."""

from __future__ import annotations


def apply_discount(price: float, percent_off: float) -> float:
    """Return price after taking percent_off % off."""
    return price - percent_off
