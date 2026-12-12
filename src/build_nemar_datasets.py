"""Write the title and the DOI of every NEMAR dataset the catalog links to.

Usage: python src/build_nemar_datasets.py --mirror <path to nemar-metadata/datasets/dataset_repos> [--check]

Reads ``dataset_description.json`` (its ``Name`` and ``DatasetDOI``) of each dataset that
``data/mappings/nemar_task_to_hed.tsv`` names, from a local mirror of the NEMAR dataset
repositories, and rewrites ``data/mappings/nemar_datasets.tsv`` with one row per dataset:
``dataset_id``, ``title``, ``dataset_doi``. The task pages read that table, so the site
builds without the mirror. A DOI is kept as the dataset states it, without a leading
``doi:``. A title keeps its letters as written (an accented name stays) but its symbols
are made ASCII, as for the published titles of the references. With ``--check`` nothing is written; the exit status is 1 when the table is out
of date. Run from the repository root.
"""

from __future__ import annotations

import argparse
import csv
import io
import json
import sys
from pathlib import Path

DATA_DIR = Path(__file__).parent.parent / "data"
LINKS = DATA_DIR / "mappings" / "nemar_task_to_hed.tsv"
TABLE = DATA_DIR / "mappings" / "nemar_datasets.tsv"
COLUMNS = ("dataset_id", "title", "dataset_doi")
# Symbols found in the dataset titles, and their ASCII forms.
_ASCII = {
    "\u2014": "-",
    "\u2013": "-",
    "\u2018": "'",
    "\u2019": "'",
    "\u201c": '"',
    "\u201d": '"',
    "\uff1a": ":",
    "\u2192": "->",
    "\u2026": "...",
}


def ascii_symbols(text: str) -> str:
    """Return `text` with its symbols made ASCII; letters outside ASCII are kept."""
    text = "".join(_ASCII.get(c, c) for c in text)
    bad = sorted({c for c in text if ord(c) > 127 and not c.isalpha()})
    if bad:
        raise SystemExit(f"no ASCII form for {', '.join(f'U+{ord(c):04X}' for c in bad)} in {text!r}")
    return text


def dataset_row(repo: Path) -> dict[str, str]:
    """Return the table row of one dataset from its dataset_description.json.

    Parameters:
        repo: The dataset's directory in the mirror.
    """
    desc = json.loads((repo / "dataset_description.json").read_text(encoding="utf-8-sig"))
    title = ascii_symbols(" ".join(str(desc.get("Name") or "").split()))
    doi = str(desc.get("DatasetDOI") or "").strip()
    doi = doi[len("doi:") :] if doi.lower().startswith("doi:") else doi
    return {"dataset_id": repo.name, "title": title, "dataset_doi": doi}


def build(mirror: Path) -> str:
    """Return the text of the table for the datasets that the NEMAR links name.

    Parameters:
        mirror: The directory holding one directory per dataset.
    """
    with LINKS.open(encoding="utf-8", newline="") as f:
        ids = sorted({row["dataset_id"] for row in csv.DictReader(f, delimiter="\t")})
    missing = [i for i in ids if not (mirror / i / "dataset_description.json").exists()]
    if missing:
        raise SystemExit(f"{len(missing)} datasets are not in the mirror, e.g. {missing[:5]}")
    out = io.StringIO()
    writer = csv.DictWriter(out, fieldnames=COLUMNS, delimiter="\t", lineterminator="\n")
    writer.writeheader()
    for dataset_id in ids:
        writer.writerow(dataset_row(mirror / dataset_id))
    return out.getvalue()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--mirror", required=True, type=Path, help="the dataset_repos directory of the NEMAR mirror")
    parser.add_argument("--check", action="store_true", help="write nothing; exit 1 when the table is out of date")
    args = parser.parse_args()
    text = build(args.mirror)
    current = TABLE.read_text(encoding="utf-8") if TABLE.exists() else ""
    if args.check:
        print("up to date" if text == current else f"{TABLE} is out of date")
        return 0 if text == current else 1
    TABLE.write_text(text, encoding="utf-8", newline="\n")
    print(f"wrote {TABLE} ({text.count(chr(10)) - 1} datasets)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
