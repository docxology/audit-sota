"""Replay the committed full star-response benchmark artifact."""

from __future__ import annotations

import hashlib
import json
import math
import pathlib
import struct
import unittest

from benchmarks.star.validate_star_artifact import validate_payload_semantics


ROOT = pathlib.Path(__file__).resolve().parents[2]
ARTIFACT = ROOT / "artifacts" / "star-response-benchmark-v1.json"


EXPECTED_ARTIFACT_SHA256 = (
    "0dca9f06933e0e54948e00d3bc6ebc94f69366eba3cb8dcc190200c562e8f5e4"
)
EXPECTED_SOURCE_COMMIT = "2e42383466e7dab1bc3e7435f5fb5dd62fabd6e7"


def bits_float(bits: str) -> float:
    return struct.unpack(">d", bytes.fromhex(bits))[0]


class StarResponseFullArtifactTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.raw = ARTIFACT.read_bytes()
        cls.payload = json.loads(cls.raw)

    def test_artifact_identity_and_full_semantic_replay(self) -> None:
        self.assertEqual(hashlib.sha256(self.raw).hexdigest(), EXPECTED_ARTIFACT_SHA256)
        self.assertEqual(self.payload["mode"], "full")
        self.assertEqual(
            self.payload["provenance"]["git_commit_at_execution"],
            EXPECTED_SOURCE_COMMIT,
        )
        self.assertFalse(self.payload["provenance"]["git_dirty_at_execution"])
        python_executable = self.payload["provenance"]["python_executable"]
        self.assertEqual(pathlib.Path(python_executable).name, python_executable)
        self.assertNotIn("/", python_executable)
        self.assertNotIn("\\", python_executable)
        self.assertEqual(len(self.payload["raw_timing_samples"]), 8 * 30 * 4)
        self.assertTrue(self.payload["all_passed"])
        validate_payload_semantics(self.payload, verify_bootstrap=True)

    def test_n11_coordinate_and_kernel_counts_are_distinct(self) -> None:
        run = self.payload["correctness_runs"][-1]
        self.assertEqual(run["n"], 11)
        self.assertEqual(run["dense_coordinate_count"], 4**11)
        self.assertEqual(run["occupation_coordinate_count"], math.comb(14, 3))
        self.assertEqual(run["radial_class_count"], math.comb(13, 2))
        self.assertGreater(4**11, 10_000 * math.comb(14, 3))
        reports = run["algorithms"]
        self.assertEqual(
            reports["dense"]["operation_counters"]["predecessor_terms"],
            5 * 11 * 4**10,
        )
        self.assertEqual(
            reports["occupation"]["operation_counters"]["predecessor_terms"],
            5 * math.comb(13, 3),
        )
        self.assertEqual(
            reports["rank"]["operation_counters"]["predecessor_terms"], 198
        )
        self.assertEqual(
            reports["closed"]["operation_counters"]["closed_form_terms"], 364
        )

    def test_runtime_claim_ceiling_uses_the_strongest_baseline(self) -> None:
        summary = self.payload["timing_summaries"][-1]
        self.assertEqual(summary["n"], 11)
        dense_observation = summary["directional_time_ratios"]["dense_over_occupation"]
        self.assertGreater(
            bits_float(dense_observation["point_estimate_binary64_bits"]), 10_000
        )
        self.assertGreater(
            bits_float(dense_observation["one_sided_lower_95_binary64_bits"]), 10_000
        )

        strict_gate = summary["runtime_10000_claim_gate"]
        self.assertEqual(strict_gate["selected_comparator_algorithm"], "rank")
        self.assertFalse(strict_gate["authorized"])
        self.assertLess(
            bits_float(strict_gate["observed_one_sided_lower_95_binary64_bits"]),
            1.0,
        )
        self.assertEqual(
            summary["fastest_symmetry_aware_same_output_algorithm"], "rank"
        )


if __name__ == "__main__":
    unittest.main()
