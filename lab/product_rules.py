"""Locate the prepared AskSolver rules oracle for offline checks."""

import os
from pathlib import Path


def product_root():
    default = Path(__file__).resolve().parents[2] / "asksolver"
    return Path(os.environ.get("ASKSOLVER_PRODUCT_ROOT", os.environ.get("RIVERLINE_PRODUCT_ROOT", default))).resolve()


def rules_command(product):
    product = Path(product).resolve()
    helper = product / "engines/rules/helper.py"
    interpreter = "Scripts/python.exe" if os.name == "nt" else "bin/python"
    python = product / ".venv-rules" / interpreter
    if not helper.is_file() or not python.is_file():
        raise RuntimeError(
            f"Prepare the AskSolver rules oracle at {product} with npm run rules:setup "
            "and set ASKSOLVER_PRODUCT_ROOT to that checkout."
        )
    return [str(python), "-B", "-u", str(helper)]
