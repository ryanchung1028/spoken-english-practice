#!/usr/bin/env python3
"""Unit tests for curriculum and extension validators."""

from __future__ import annotations

import copy
import unittest

from validate_curriculum import validate_manifest
from validate_extension import validate_extension


def manifest() -> dict:
    return {
        "schema": "spoken-english-curriculum",
        "curriculum_id": "test-route",
        "curriculum_version": 1,
        "base_total_days": 2,
        "current_total_days": 2,
        "stages": [
            {
                "id": "base",
                "label": "Base",
                "start_global_day": 1,
                "end_global_day": 2,
                "day_count": 2,
            }
        ],
        "days": [
            {"id": "base-01", "stage_id": "base", "stage_day": 1, "global_day": 1, "title": "One"},
            {"id": "base-02", "stage_id": "base", "stage_day": 2, "global_day": 2, "title": "Two"},
        ],
        "extensions": [],
    }


def extended_manifest() -> dict:
    value = copy.deepcopy(manifest())
    value["curriculum_version"] = 2
    value["current_total_days"] = 3
    value["stages"].append(
        {
            "id": "extension",
            "label": "Extension",
            "start_global_day": 3,
            "end_global_day": 3,
            "day_count": 1,
        }
    )
    value["days"].append(
        {"id": "extension-01", "stage_id": "extension", "stage_day": 1, "global_day": 3, "title": "Three"}
    )
    value["extensions"] = [
        {
            "version": 2,
            "from_global_day": 3,
            "to_global_day": 3,
            "purpose": "Test continuation",
            "source_basis": "Confirmed test need",
        }
    ]
    return value


class CurriculumValidatorTests(unittest.TestCase):
    def test_accepts_valid_manifest(self) -> None:
        self.assertEqual(validate_manifest(manifest()), [])

    def test_rejects_duplicate_day_id(self) -> None:
        value = manifest()
        value["days"][1]["id"] = "base-01"
        self.assertTrue(any("duplicate day id" in item for item in validate_manifest(value)))

    def test_accepts_append_only_extension(self) -> None:
        self.assertEqual(validate_extension(manifest(), extended_manifest()), [])

    def test_rejects_changed_old_day(self) -> None:
        value = extended_manifest()
        value["days"][0]["title"] = "Reassigned"
        self.assertTrue(any("identical prefix" in item for item in validate_extension(manifest(), value)))

    def test_rejects_missing_extension_history(self) -> None:
        value = extended_manifest()
        value["extensions"] = []
        self.assertTrue(any("extensions must include" in item for item in validate_extension(manifest(), value)))


if __name__ == "__main__":
    unittest.main()
