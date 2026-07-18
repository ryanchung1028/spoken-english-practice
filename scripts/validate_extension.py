#!/usr/bin/env python3
"""Validate that a new curriculum manifest is an append-only extension."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Any

from validate_curriculum import load_json, validate_manifest


def validate_extension(old: dict[str, Any], new: dict[str, Any]) -> list[str]:
    errors = [f"old manifest: {item}" for item in validate_manifest(old)]
    errors.extend(f"new manifest: {item}" for item in validate_manifest(new))
    if errors:
        return errors

    if new["curriculum_id"] != old["curriculum_id"]:
        errors.append("curriculum_id changed; an extension must keep the same identity")
    if new["curriculum_version"] <= old["curriculum_version"]:
        errors.append("curriculum_version must increase")
    if new["base_total_days"] != old["base_total_days"]:
        errors.append("base_total_days changed")
    if new["current_total_days"] <= old["current_total_days"]:
        errors.append("current_total_days must increase for an extension")

    old_days = old["days"]
    new_days = new["days"]
    if new_days[: len(old_days)] != old_days:
        mismatch = next(
            (
                index + 1
                for index, (old_day, new_day) in enumerate(zip(old_days, new_days))
                if old_day != new_day
            ),
            None,
        )
        suffix = f"; first mismatch is global day {mismatch}" if mismatch else ""
        errors.append(f"old days are not an identical prefix of new days{suffix}")

    added_start = old["current_total_days"] + 1
    added_end = new["current_total_days"]
    extensions = new.get("extensions", [])
    matching_entry = any(
        isinstance(item, dict)
        and item.get("version") == new["curriculum_version"]
        and item.get("from_global_day") == added_start
        and item.get("to_global_day") == added_end
        and isinstance(item.get("purpose"), str)
        and item["purpose"].strip()
        and isinstance(item.get("source_basis"), str)
        and item["source_basis"].strip()
        for item in extensions
    )
    if not matching_entry:
        errors.append(
            "extensions must include an entry for the new version and the exact added range "
            f"{added_start}-{added_end}, with purpose and source_basis"
        )

    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("old_manifest", type=Path)
    parser.add_argument("new_manifest", type=Path)
    args = parser.parse_args(argv)

    try:
        old = load_json(args.old_manifest)
        new = load_json(args.new_manifest)
    except ValueError as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1

    errors = validate_extension(old, new)
    if errors:
        print("FAIL: extension validation found errors:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1

    added = new["current_total_days"] - old["current_total_days"]
    print(
        "PASS: append-only extension preserves "
        f"{old['current_total_days']} existing days and adds {added} days "
        f"in curriculum version {new['curriculum_version']}."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
