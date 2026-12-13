"""Turn every latex/figures/*.tex file into docs/figures/*.svg.

Needs pdflatex and pdftocairo. GitHub runs this for you automatically.
"""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "latex" / "figures"
TARGET = ROOT / "docs" / "figures"
MACROS = (ROOT / "latex" / "macros.tex").as_posix()

for tool in ("pdflatex", "pdftocairo"):
    if shutil.which(tool) is None:
        sys.exit(f"Cannot find {tool}. Install it, or let GitHub build the figures.")

TARGET.mkdir(parents=True, exist_ok=True)
failed = []

for figure in sorted(SOURCE.glob("*.tex")):
    with tempfile.TemporaryDirectory() as tmp:
        wrapper = Path(tmp) / "wrapper.tex"
        wrapper.write_text(
            "\\documentclass[border=4pt]{standalone}\n"
            f"\\input{{{MACROS}}}\n"
            "\\begin{document}\n"
            f"\\input{{{figure.as_posix()}}}\n"
            "\\end{document}\n",
            encoding="utf-8",
        )
        result = subprocess.run(
            ["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "wrapper.tex"],
            cwd=tmp, capture_output=True, text=True, errors="replace",
        )
        if result.returncode != 0:
            failed.append(figure.name)
            print(f"--- {figure.name} failed ---\n{result.stdout[-1500:]}")
            continue
        subprocess.run(
            ["pdftocairo", "-svg", "wrapper.pdf", str(TARGET / f"{figure.stem}.svg")],
            cwd=tmp, check=True,
        )
        print(f"built {figure.stem}.svg")

if failed:
    sys.exit("Figures that failed: " + ", ".join(failed))
