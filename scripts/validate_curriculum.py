#!/usr/bin/env python3
"""Validate a spoken-English curriculum manifest and optional Markdown file."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any


DAY_HEADING = re.compile(
    r"^##\s+(?:\[[^\]]+\]\s+)?(?P<label>.+?)\s+Day\s+(?P<day>\d+)\s*[|｜]\s*(?P<title>.+?)\s*$",
    re.IGNORECASE,
)


def load_json(path: Path) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise ValueError(f"file not found: {path}") from exc
    except json.JSONDecodeError as exc:
        raise ValueError(f"invalid JSON in {path}: line {exc.lineno}, column {exc.colno}") from exc
    if not isinstance(value, dict):
        raise ValueError(f"top-level JSON value in {path} must be an object")
    return value


def _positive_int(value: Any) -> bool:
    return isinstance(value, int) and not isinstance(value, bool) and value > 0


def validate_manifest(manifest: dict[str, Any]) -> list[str]:
    errors: list[str] = []

    if manifest.get("schema") != "spoken-english-curriculum":
        errors.append("schema must equal 'spoken-english-curriculum'")

    curriculum_id = manifest.get("curriculum_id")
    if not isinstance(curriculum_id, str) or not curriculum_id.strip():
        errors.append("curriculum_id must be a non-empty string")

    for key in ("curriculum_version", "base_total_days", "current_total_days"):
        if not _positive_int(manifest.get(key)):
            errors.append(f"{key} must be a positive integer")

    stages = manifest.get("stages")
    days = manifest.get("days")
    extensions = manifest.get("extensions")
    if not isinstance(stages, list) or not stages:
        errors.append("stages must be a non-empty array")
        stages = []
    if not isinstance(days, list) or not days:
        errors.append("days must be a non-empty array")
        days = []
    if not isinstance(extensions, list):
        errors.append("extensions must be an array")

    total = manifest.get("current_total_days")
    base_total = manifest.get("base_total_days")
    if _positive_int(total) and len(days) != total:
        errors.append(f"current_total_days is {total}, but days contains {len(days)} entries")
    if _positive_int(base_total) and _positive_int(total) and base_total > total:
        errors.append("base_total_days cannot exceed current_total_days")

    stage_ids: set[str] = set()
    stage_ranges: dict[str, tuple[int, int]] = {}
    expected_stage_start = 1
    for index, stage in enumerate(stages, start=1):
        prefix = f"stages[{index - 1}]"
        if not isinstance(stage, dict):
            errors.append(f"{prefix} must be an object")
            continue
        stage_id = stage.get("id")
        label = stage.get("label")
        start = stage.get("start_global_day")
        end = stage.get("end_global_day")
        count = stage.get("day_count")
        if not isinstance(stage_id, str) or not stage_id.strip():
            errors.append(f"{prefix}.id must be a non-empty string")
            continue
        if stage_id in stage_ids:
            errors.append(f"duplicate stage id: {stage_id}")
        stage_ids.add(stage_id)
        if not isinstance(label, str) or not label.strip():
            errors.append(f"{prefix}.label must be a non-empty string")
        if not all(_positive_int(value) for value in (start, end, count)):
            errors.append(f"{prefix} range fields must be positive integers")
            continue
        if start != expected_stage_start:
            errors.append(f"{prefix}.start_global_day must be {expected_stage_start}, got {start}")
        if end < start or count != end - start + 1:
            errors.append(f"{prefix}.day_count does not match its inclusive range")
        stage_ranges[stage_id] = (start, end)
        expected_stage_start = end + 1

    if _positive_int(total) and stages and expected_stage_start - 1 != total:
        errors.append("stage ranges do not end at current_total_days")

    day_ids: set[str] = set()
    per_stage: dict[str, list[dict[str, Any]]] = {stage_id: [] for stage_id in stage_ids}
    for index, day in enumerate(days, start=1):
        prefix = f"days[{index - 1}]"
        if not isinstance(day, dict):
            errors.append(f"{prefix} must be an object")
            continue
        day_id = day.get("id")
        stage_id = day.get("stage_id")
        stage_day = day.get("stage_day")
        global_day = day.get("global_day")
        title = day.get("title")
        if not isinstance(day_id, str) or not day_id.strip():
            errors.append(f"{prefix}.id must be a non-empty string")
        elif day_id in day_ids:
            errors.append(f"duplicate day id: {day_id}")
        else:
            day_ids.add(day_id)
        if stage_id not in stage_ids:
            errors.append(f"{prefix}.stage_id references unknown stage: {stage_id!r}")
        if not _positive_int(stage_day):
            errors.append(f"{prefix}.stage_day must be a positive integer")
        if global_day != index:
            errors.append(f"{prefix}.global_day must be {index}, got {global_day!r}")
        if not isinstance(title, str) or not title.strip():
            errors.append(f"{prefix}.title must be a non-empty string")
        if isinstance(stage_id, str) and stage_id in per_stage:
            per_stage[stage_id].append(day)

    for stage_id, stage_days in per_stage.items():
        expected_range = stage_ranges.get(stage_id)
        if not expected_range:
            continue
        start, end = expected_range
        if len(stage_days) != end - start + 1:
            errors.append(f"stage {stage_id} day count does not match its declared range")
            continue
        for expected_stage_day, day in enumerate(stage_days, start=1):
            if day.get("stage_day") != expected_stage_day:
                errors.append(
                    f"stage {stage_id} has stage_day {day.get('stage_day')!r}; expected {expected_stage_day}"
                )
            expected_global = start + expected_stage_day - 1
            if day.get("global_day") != expected_global:
                errors.append(
                    f"stage {stage_id} stage_day {expected_stage_day} must map to global_day {expected_global}"
                )

    return errors


def validate_curriculum_markdown(manifest: dict[str, Any], path: Path) -> list[str]:
    errors: list[str] = []
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except FileNotFoundError:
        return [f"curriculum file not found: {path}"]

    headings: list[tuple[int, str]] = []
    for line in lines:
        match = DAY_HEADING.match(line)
        if match:
            headings.append((int(match.group("day")), match.group("title").strip()))

    days = manifest.get("days")
    if not isinstance(days, list):
        return ["manifest days is not an array; Markdown comparison skipped"]
    if len(headings) != len(days):
        errors.append(
            f"curriculum has {len(headings)} parseable day headings; manifest has {len(days)} days"
        )
        return errors

    for index, ((heading_day, heading_title), day) in enumerate(zip(headings, days), start=1):
        if not isinstance(day, dict):
            continue
        if heading_day != day.get("stage_day"):
            errors.append(
                f"Markdown heading {index} uses stage Day {heading_day}; manifest uses {day.get('stage_day')!r}"
            )
        if " ".join(heading_title.split()) != " ".join(str(day.get("title", "")).split()):
            errors.append(f"Markdown heading {index} title does not match manifest day title")
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path, help="path to curriculum-manifest.json")
    parser.add_argument("--curriculum", type=Path, help="optional curriculum Markdown to compare")
    args = parser.parse_args(argv)

    try:
        manifest = load_json(args.manifest)
    except ValueError as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1

    errors = validate_manifest(manifest)
    if args.curriculum:
        errors.extend(validate_curriculum_markdown(manifest, args.curriculum))

    if errors:
        print("FAIL: curriculum validation found errors:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1

    print(
        "PASS: "
        f"{manifest['curriculum_id']} v{manifest['curriculum_version']} has "
        f"{manifest['current_total_days']} valid days across {len(manifest['stages'])} stages."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
