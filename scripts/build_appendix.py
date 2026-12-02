"""Collect the project source code into a plain-text appendix.

Reads every .py file in src/ and scripts/, plus the code cells of every
notebook in notebooks/, and writes them to report/appendix_code.txt.
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "report" / "appendix_code.txt"


def read_notebook(path):
    """Return the code cells of a notebook as a single string."""
    notebook = json.loads(path.read_text(encoding="utf-8"))
    cells = []
    for cell in notebook.get("cells", []):
        if cell.get("cell_type") != "code":
            continue
        source = "".join(cell.get("source", [])).rstrip()
        if source:
            cells.append(source)
    return "\n\n".join(cells)


def format_block(path, code):
    """Return the code with a file-name header above it."""
    name = path.relative_to(ROOT).as_posix()
    rule = "=" * 72
    body = code.rstrip() or "(no code)"
    return f"{rule}\n{name}\n{rule}\n{body}\n"


def main():
    """Build the appendix file."""
    blocks = []
    for folder in ("src", "scripts"):
        for path in sorted((ROOT / folder).glob("*.py")):
            blocks.append(format_block(path, path.read_text(encoding="utf-8")))
    for path in sorted((ROOT / "notebooks").glob("*.ipynb")):
        blocks.append(format_block(path, read_notebook(path)))

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text("\n\n".join(blocks), encoding="utf-8")
    print(f"Wrote {len(blocks)} files to {OUTPUT.relative_to(ROOT).as_posix()}")


if __name__ == "__main__":
    main()
