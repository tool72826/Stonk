"""GATE-001 Item 3 — reachability tests ONLY (architect scope).

Imports resolve; no network; NO market assertions.
"""
import importlib

SUBPACKAGES = [
    "stonk",
    "stonk.common",
    "stonk.calendar",
    "stonk.data",
    "stonk.reference",
    "stonk.costs",
    "stonk.backtest",
    "stonk.research",
    "stonk.risk",
    "stonk.execution",
    "stonk.rl",
]


def test_every_subpackage_imports():
    for name in SUBPACKAGES:
        assert importlib.import_module(name) is not None, name


def test_every_module_carries_a_docstring():
    for name in SUBPACKAGES:
        module = importlib.import_module(name)
        assert module.__doc__ and module.__doc__.strip(), name
