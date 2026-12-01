"""Check static Jinja analysis on one explicitly supplied local model file."""

import argparse
from pathlib import Path

from atlas.dune.jinja_static import StaticTemplate, literal_list_macros


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("model", type=Path, help="Local model SQL file you have permission to use")
    parser.add_argument("--macros", type=Path, help="Optional local SQL file with literal-list macros")
    args = parser.parse_args()

    macros = literal_list_macros(args.macros.read_text(encoding="utf-8")) if args.macros else {}
    template = StaticTemplate(macros)
    if not template.parse(args.model.read_text(encoding="utf-8")):
        parser.exit(1, "Jinja analysis could not parse the supplied model.\n")
    unresolved = sum(row["resolution"] == "UNRESOLVED" for row in template.refs + template.sources)
    print(f"Jinja parsed. Model references: {len(template.refs)}. Source references: {len(template.sources)}.")
    print(f"Unresolved references: {unresolved}. Analysis diagnostics: {len(template.errors)}.")


if __name__ == "__main__":
    main()
