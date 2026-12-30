"""What every `demo-*` command does before its work: the argument parser and the console."""

from __future__ import annotations

import argparse
import sys


def parser(doc: str | None) -> argparse.ArgumentParser:
    """An argument parser whose help is the module docstring, line breaks kept."""
    return argparse.ArgumentParser(
        description=doc, formatter_class=argparse.RawDescriptionHelpFormatter
    )


def prepare_console() -> None:
    """UTF-8 output; called first in every `main`.

    Windows consoles default to a legacy code page and demo data is rarely ASCII.
    """
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
