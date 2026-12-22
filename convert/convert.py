#!/usr/bin/env python3
"""Convert ERD JSON to PlantUML Chen notation.

Default behavior is deliberately permissive: it converts every recognizable
item and does not enforce ERD connectivity/cardinality rules. Items that cannot
be represented as a normal PlantUML statement are retained as source comments
instead of being silently discarded.

Use --validasi to run structural checks before writing output. Validation never
repairs or rewrites the input. If validation fails, no PUML file is written.

Expected JSON shape:
{
  "EntityTypes": ["Person", "Dependent, weak"],
  "RelationshipTypes": ["owns", "has, identifying"],
  "assign": [
    "Person, owns, (0,N)",
    "Dependent, has, (1,1)"
  ],
  "has_attribute": [
    "Person, PersonID, key",
    "Dependent, Name, normal"
  ]
}

Examples:
  # Permissive conversion (default)
  python erd_converter.py input.json output.puml
  python erd_converter.py convert input.json -o output.puml

  # Convert only when structural validation passes
  python erd_converter.py input.json output.puml --validasi
  python erd_converter.py batch ./input ./converted --recursive --validasi
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

VERSION = "3.0.0"

# Cardinality contains a comma. Capture the whole parenthesized value as one
# field, and allow an optional fourth field for a role name.
ASSIGN_RE = re.compile(
    r"^\s*(?P<entity>[^,]+?)\s*,\s*(?P<relationship>[^,]+?)\s*,\s*"
    r"(?P<cardinality>\([^)]*\))\s*(?:,\s*(?P<role>.*?))?\s*$"
)

# The validator accepts the common min/max forms used in this dataset.
CARDINALITY_RE = re.compile(r"^\(\s*(0|1)\s*,\s*(1|N)\s*\)$", re.IGNORECASE)

EXPECTED_ARRAYS = ("EntityTypes", "RelationshipTypes", "assign", "has_attribute")


class ERDValidationError(ValueError):
    """Raised when --validasi finds one or more structural problems."""


def _as_items(data: dict[str, Any], key: str) -> list[str]:
    """Read a JSON value as item strings without imposing ERD validation."""
    values = data.get(key, [])
    if values is None:
        return []
    if isinstance(values, list):
        return [str(value).strip() for value in values]
    # In permissive mode, retain a scalar as one item rather than iterating
    # through its characters or dropping it. --validasi will flag this shape.
    return [str(values).strip()]


def _declaration(item: str) -> tuple[str, str]:
    """Return (name, stereotype); omitted stereotypes default to normal."""
    parts = item.split(",", 1)
    name = parts[0].strip()
    stereotype = parts[1].strip() if len(parts) > 1 else "normal"
    return name, stereotype or "normal"


def _attribute(item: str) -> tuple[str, str, str] | None:
    """Return (owner, attribute name, stereotype), or None if unparseable."""
    parts = item.split(",", 2)
    if len(parts) < 2:
        return None
    owner = parts[0].strip()
    name = parts[1].strip()
    stereotype = parts[2].strip() if len(parts) > 2 else "normal"
    return owner, name, stereotype or "normal"


def _assign(item: str) -> tuple[str, str, str, str | None] | None:
    """Return entity, relationship, cardinality and optional role name."""
    match = ASSIGN_RE.match(item)
    if not match:
        return None
    return (
        match.group("entity").strip(),
        match.group("relationship").strip(),
        match.group("cardinality").strip(),
        (match.group("role") or "").strip() or None,
    )


def _stereotype_suffix(stereotype: str) -> str:
    if not stereotype or stereotype.lower() == "normal":
        return ""
    return f" <<{stereotype}>>"


def validate_data(data: Any) -> list[str]:
    """Return structural validation errors; do not change or repair source data.

    Checks:
      * JSON root and the four expected collections have the expected shape.
      * Entity/relationship declarations have non-empty, unique names.
      * Attributes refer to a declared entity or relationship.
      * Every assign entry is parseable and refers to declared endpoints.
      * Cardinalities use (0,1), (1,1), (0,N), or (1,N).
      * Every declared relationship has at least two assign entries.

    This is an ERD-structure check, not a substitute for running PlantUML.
    """
    errors: list[str] = []
    if not isinstance(data, dict):
        return ["JSON root harus berupa object/dictionary."]

    collections: dict[str, list[Any]] = {}
    for key in EXPECTED_ARRAYS:
        if key not in data:
            errors.append(f"Key '{key}' tidak ditemukan.")
            collections[key] = []
        elif not isinstance(data[key], list):
            errors.append(f"'{key}' harus berupa JSON array/list.")
            collections[key] = []
        else:
            collections[key] = data[key]

    entity_names: list[str] = []
    relationship_names: list[str] = []

    def parse_declarations(key: str, destination: list[str]) -> None:
        for index, raw in enumerate(collections[key], start=1):
            if not isinstance(raw, str):
                errors.append(f"{key}[{index}] harus berupa string.")
                continue
            name, _stereotype = _declaration(raw)
            if not name:
                errors.append(f"{key}[{index}] memiliki nama kosong.")
            else:
                destination.append(name)

    parse_declarations("EntityTypes", entity_names)
    parse_declarations("RelationshipTypes", relationship_names)

    if not entity_names:
        errors.append("EntityTypes harus mendeklarasikan minimal satu entity.")

    for label, names in (("EntityTypes", entity_names), ("RelationshipTypes", relationship_names)):
        duplicates = sorted(name for name, count in Counter(names).items() if count > 1)
        for name in duplicates:
            errors.append(f"Nama '{name}' dideklarasikan lebih dari sekali di {label}.")

    overlap = sorted(set(entity_names) & set(relationship_names))
    for name in overlap:
        errors.append(f"Nama '{name}' dipakai sekaligus sebagai entity dan relationship.")

    entity_set = set(entity_names)
    relationship_set = set(relationship_names)
    declared_owners = entity_set | relationship_set

    seen_attributes: set[tuple[str, str]] = set()
    for index, raw in enumerate(collections["has_attribute"], start=1):
        if not isinstance(raw, str):
            errors.append(f"has_attribute[{index}] harus berupa string.")
            continue
        parsed = _attribute(raw)
        if parsed is None:
            errors.append(
                f"has_attribute[{index}] tidak terbaca; format: 'Owner, Attribute, stereotype'."
            )
            continue
        owner, attribute_name, _stereotype = parsed
        if not owner:
            errors.append(f"has_attribute[{index}] tidak memiliki owner.")
        elif owner not in declared_owners:
            errors.append(
                f"Owner atribut '{owner}' pada has_attribute[{index}] tidak dideklarasikan."
            )
        if not attribute_name:
            errors.append(f"has_attribute[{index}] tidak memiliki nama atribut.")
        if owner and attribute_name:
            pair = (owner, attribute_name)
            if pair in seen_attributes:
                errors.append(f"Atribut '{attribute_name}' pada '{owner}' terduplikasi.")
            seen_attributes.add(pair)

    relationship_assign_counts: Counter[str] = Counter()
    for index, raw in enumerate(collections["assign"], start=1):
        if not isinstance(raw, str):
            errors.append(f"assign[{index}] harus berupa string.")
            continue
        parsed = _assign(raw)
        if parsed is None:
            errors.append(
                f"assign[{index}] tidak terbaca; format: 'Entity, Relationship, (min,max)[, role]'."
            )
            continue
        entity_name, relationship_name, cardinality, _role = parsed
        if entity_name not in entity_set:
            errors.append(
                f"Entity '{entity_name}' pada assign[{index}] tidak dideklarasikan di EntityTypes."
            )
        if relationship_name not in relationship_set:
            errors.append(
                f"Relationship '{relationship_name}' pada assign[{index}] tidak dideklarasikan di RelationshipTypes."
            )
        if not CARDINALITY_RE.fullmatch(cardinality):
            errors.append(
                f"Kardinalitas '{cardinality}' pada assign[{index}] tidak dikenali; "
                "gunakan (0,1), (1,1), (0,N), atau (1,N)."
            )
        if relationship_name:
            relationship_assign_counts[relationship_name] += 1

    for relationship_name in relationship_names:
        count = relationship_assign_counts[relationship_name]
        if count < 2:
            errors.append(
                f"Relationship '{relationship_name}' hanya memiliki {count} assign; "
                "minimal harus memiliki 2 assign."
            )

    return errors


def convert_data(data: dict[str, Any]) -> str:
    """Convert JSON data to @startchen source without ERD validation.

    No relationship is required to have two assign statements in this mode.
    Every declared entity and relationship is emitted. Unparseable assignments
    and attributes whose owner is undeclared are retained as comments so they
    are visible in the output rather than silently disappearing.
    """
    if not isinstance(data, dict):
        raise TypeError("JSON root harus berupa object/dictionary.")

    entities = [_declaration(item) for item in _as_items(data, "EntityTypes")]
    relationships = [_declaration(item) for item in _as_items(data, "RelationshipTypes")]

    entity_names = {name for name, _ in entities}
    relationship_names = {name for name, _ in relationships}
    declared_owners = entity_names | relationship_names

    attributes_by_owner: dict[str, list[tuple[str, str]]] = defaultdict(list)
    unattached_attributes: list[str] = []
    for item in _as_items(data, "has_attribute"):
        parsed_attribute = _attribute(item)
        if parsed_attribute is None:
            unattached_attributes.append(f"' Unparsed has_attribute entry: {item}")
            continue
        owner, attribute_name, stereotype = parsed_attribute
        if owner in declared_owners:
            attributes_by_owner[owner].append((attribute_name, stereotype))
        else:
            unattached_attributes.append(f"' Unattached has_attribute entry: {item}")

    lines: list[str] = ["@startchen", ""]

    for name, stereotype in entities:
        lines.append(f"entity {name}{_stereotype_suffix(stereotype)} {{")
        for attribute_name, attribute_stereotype in attributes_by_owner.get(name, []):
            lines.append(f"  {attribute_name}{_stereotype_suffix(attribute_stereotype)}")
        lines.extend(["}", ""])

    for name, stereotype in relationships:
        lines.append(f"relationship {name}{_stereotype_suffix(stereotype)} {{")
        for attribute_name, attribute_stereotype in attributes_by_owner.get(name, []):
            lines.append(f"  {attribute_name}{_stereotype_suffix(attribute_stereotype)}")
        lines.extend(["}", ""])

    # Emit every parseable assign, including a single assign or an assign whose
    # endpoint is not declared. The latter is intentionally not auto-corrected.
    for item in _as_items(data, "assign"):
        parsed = _assign(item)
        if parsed is None:
            lines.append(f"' Unparsed assign entry: {item}")
            continue
        entity_name, relationship_name, cardinality, role_name = parsed
        if role_name:
            lines.append(f"' RoleName: {role_name}")
        lines.append(f"{entity_name} -{cardinality}- {relationship_name}")

    if unattached_attributes:
        lines.append("")
        lines.extend(unattached_attributes)

    lines.extend(["", "@endchen"])
    return "\n".join(lines) + "\n"


def convert_file(input_path: Path, output_path: Path, validate: bool = False) -> None:
    with input_path.open("r", encoding="utf-8-sig") as handle:
        data = json.load(handle)

    if validate:
        errors = validate_data(data)
        if errors:
            raise ERDValidationError(
                "Validasi gagal:\n- " + "\n- ".join(errors)
            )

    # Conversion and output writing happen only after validation succeeds.
    output_text = convert_data(data)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(output_text, encoding="utf-8")


def command_convert(args: argparse.Namespace) -> int:
    input_path = Path(args.input)
    output_path = Path(args.output_option or args.output or input_path.with_suffix(".puml"))
    try:
        convert_file(input_path, output_path, validate=args.validasi)
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    mode = " (validated)" if args.validasi else " (permissive; validation off)"
    print(f"Generated: {output_path}{mode}")
    return 0


def command_batch(args: argparse.Namespace) -> int:
    input_dir = Path(args.input_dir)
    output_dir = Path(args.output_dir)
    pattern = args.pattern
    files = sorted(input_dir.rglob(pattern) if args.recursive else input_dir.glob(pattern))
    files = [path for path in files if path.is_file()]

    report_rows: list[dict[str, str]] = []
    succeeded = 0
    failed = 0
    skipped = 0

    for source in files:
        relative_path = source.relative_to(input_dir)
        destination = (output_dir / relative_path).with_suffix(".puml")

        if destination.exists() and not args.overwrite:
            status = "SKIPPED"
            error = "Output already exists; use --overwrite to replace it."
            skipped += 1
            print(f"SKIP: {source} -> {destination} (already exists)")
        else:
            try:
                convert_file(source, destination, validate=args.validasi)
                status = "SUCCESS"
                error = ""
                succeeded += 1
                print(f"OK: {source} -> {destination}")
            except Exception as exc:
                status = "FAILED"
                error = str(exc)
                failed += 1
                print(f"ERROR: {source}: {exc}", file=sys.stderr)

        report_rows.append(
            {
                "input_file": str(source),
                "output_file": str(destination),
                "status": status,
                "error": error,
            }
        )

    if args.report:
        report_path = Path(args.report)
        report_path.parent.mkdir(parents=True, exist_ok=True)
        with report_path.open("w", newline="", encoding="utf-8-sig") as handle:
            writer = csv.DictWriter(
                handle,
                fieldnames=["input_file", "output_file", "status", "error"],
            )
            writer.writeheader()
            writer.writerows(report_rows)
        print(f"Report: {report_path}")

    print(
        f"\nBatch finished: {succeeded} generated, {failed} failed, "
        f"{skipped} skipped, {len(files)} input file(s)."
    )
    return 1 if failed else 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="erd_converter.py",
        description=(
            "Convert ERD JSON into PlantUML Chen notation. "
            "Validation is off by default; use --validasi to enable it."
        ),
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {VERSION}")
    subparsers = parser.add_subparsers(dest="command", required=True)

    convert_parser = subparsers.add_parser("convert", help="Convert one JSON file to PUML.")
    convert_parser.add_argument("input", help="Input JSON file.")
    convert_parser.add_argument("output", nargs="?", help="Output PUML file (optional).")
    convert_parser.add_argument("-o", "--output", dest="output_option", help="Output PUML file.")
    convert_parser.add_argument(
        "--validasi", action="store_true",
        help="Validate ERD structure before writing; fail without creating output if invalid.",
    )
    convert_parser.set_defaults(func=command_convert)

    batch_parser = subparsers.add_parser("batch", help="Convert multiple JSON files in a folder.")
    batch_parser.add_argument("input_dir", help="Folder containing JSON files.")
    batch_parser.add_argument("output_dir", help="Folder for generated PUML files.")
    batch_parser.add_argument("--pattern", default="*.json", help="Input filename pattern (default: *.json).")
    batch_parser.add_argument("--recursive", action="store_true", help="Search subfolders recursively.")
    batch_parser.add_argument("--overwrite", action="store_true", help="Replace existing PUML files.")
    batch_parser.add_argument("--report", help="Optional CSV report path.")
    batch_parser.add_argument(
        "--validasi", action="store_true",
        help="Validate each ERD before writing; invalid inputs are marked FAILED in the report.",
    )
    batch_parser.set_defaults(func=command_batch)
    return parser


def main(argv: list[str] | None = None) -> int:
    arguments = list(sys.argv[1:] if argv is None else argv)
    # Backward-friendly shorthand: python erd_converter.py input.json output.puml
    if arguments and arguments[0] not in {"convert", "batch", "-h", "--help", "--version"}:
        arguments.insert(0, "convert")
    parser = build_parser()
    args = parser.parse_args(arguments)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
