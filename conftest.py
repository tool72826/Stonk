"""Pytest bootstrap for the GATE-001 reachability suite — adds src/ to sys.path."""
import pathlib
import sys

SRC = pathlib.Path(__file__).resolve().parent / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))
