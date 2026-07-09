#!/usr/bin/env python3
"""Generate the CV home page (docs/index.md) from validated YAML.

Loads the CV content, validates it against the LinkML schema (hard-failing on any
error), and renders it through a Jinja2 template. This is wired into the `just`
doc build so the site always reflects the current, schema-valid data.
"""

from __future__ import annotations

import sys
from pathlib import Path

import yaml
from jinja2 import Environment, FileSystemLoader, StrictUndefined
from linkml.validator import validate

ROOT = Path(__file__).resolve().parent.parent
SCHEMA_PATH = ROOT / "src" / "about_me" / "schema" / "about_me.yaml"
DATA_PATH = ROOT / "tests" / "data" / "valid" / "CV-001.yaml"
TEMPLATE_DIR = ROOT / "scripts" / "templates"
TEMPLATE_NAME = "index.md.j2"
OUTPUT_PATH = ROOT / "docs" / "index.md"
TARGET_CLASS = "CV"


def load_data() -> dict:
    with DATA_PATH.open() as handle:
        return yaml.safe_load(handle)


def validate_data(instance: dict) -> None:
    report = validate(instance, str(SCHEMA_PATH), TARGET_CLASS)
    if report.results:
        print(f"ERROR: {DATA_PATH} failed schema validation:", file=sys.stderr)
        for result in report.results:
            print(f"  - [{result.severity}] {result.message}", file=sys.stderr)
        sys.exit(1)


def render(instance: dict) -> str:
    env = Environment(
        loader=FileSystemLoader(str(TEMPLATE_DIR)),
        undefined=StrictUndefined,
        trim_blocks=True,
        lstrip_blocks=True,
        keep_trailing_newline=True,
    )
    template = env.get_template(TEMPLATE_NAME)
    return template.render(**instance)


def main() -> None:
    instance = load_data()
    validate_data(instance)
    OUTPUT_PATH.write_text(render(instance))
    print(f"Wrote {OUTPUT_PATH.relative_to(ROOT)} from {DATA_PATH.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
