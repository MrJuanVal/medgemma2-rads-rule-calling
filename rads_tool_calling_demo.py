#!/usr/bin/env python3
"""Deterministic Multi-RADS JSON Schema Tool-Calling Demo (Zero-PHI, Not a Medical Device)."""
import argparse
import json
import os
import sys
from typing import Any, Dict

DISCLAIMER = "Research & educational prototype only — Not a medical device. Zero-PHI synthetic inputs only."

TOOL_SCHEMAS = [
    {
        "type": "function",
        "function": {
            "name": "evaluate_tirads_nodule",
            "description": "Deterministic ACR TI-RADS point summation and size-stratified FNA/follow-up threshold calculator.",
            "parameters": {
                "type": "object",
                "properties": {
                    "composition_pts": {"type": "integer", "enum": [0, 1, 2]},
                    "echogenicity_pts": {"type": "integer", "enum": [0, 1, 2, 3]},
                    "shape_pts": {"type": "integer", "enum": [0, 3]},
                    "margin_pts": {"type": "integer", "enum": [0, 2, 3]},
                    "foci_pts": {"type": "integer", "enum": [0, 1, 2, 3]},
                    "max_size_mm": {"type": "number", "minimum": 0},
                },
                "required": ["composition_pts", "echogenicity_pts", "shape_pts", "margin_pts", "foci_pts", "max_size_mm"],
            },
        },
    }
]


def evaluate_tirads_nodule(
    composition_pts: int,
    echogenicity_pts: int,
    shape_pts: int,
    margin_pts: int,
    foci_pts: int,
    max_size_mm: float,
) -> Dict[str, Any]:
    pts = composition_pts + echogenicity_pts + shape_pts + margin_pts + foci_pts
    if pts == 0:
        cat, action = "TR1", "No FNA"
    elif pts <= 2:
        cat, action = "TR2", "No FNA"
    elif pts == 3:
        cat = "TR3"
        action = "FNA recommended" if max_size_mm >= 25.0 else ("Follow-up US" if max_size_mm >= 15.0 else "No FNA")
    elif 4 <= pts <= 6:
        cat = "TR4"
        action = "FNA recommended" if max_size_mm >= 15.0 else ("Follow-up US" if max_size_mm >= 10.0 else "No FNA")
    else:
        cat = "TR5"
        action = "FNA recommended" if max_size_mm >= 10.0 else ("Follow-up US" if max_size_mm >= 5.0 else "No FNA")
    return {"category": cat, "points": pts, "action": action, "disclaimer": DISCLAIMER}


def evaluate_birads_descriptor(
    incomplete_workup: bool,
    benign_only: bool,
    probably_benign_criteria: bool,
    suspicion_level: str,
) -> Dict[str, Any]:
    if incomplete_workup:
        return {"category": "BI-RADS 0", "action": "Additional imaging evaluation", "disclaimer": DISCLAIMER}
    if suspicion_level == "high":
        return {"category": "BI-RADS 5", "action": "Tissue diagnosis required", "disclaimer": DISCLAIMER}
    if suspicion_level in {"low", "moderate"}:
        return {"category": "BI-RADS 4", "action": "Tissue diagnosis recommended", "disclaimer": DISCLAIMER}
    if probably_benign_criteria:
        return {"category": "BI-RADS 3", "action": "Short-interval follow-up (6 months)", "disclaimer": DISCLAIMER}
    if benign_only:
        return {"category": "BI-RADS 2", "action": "Routine screening", "disclaimer": DISCLAIMER}
    return {"category": "BI-RADS 1", "action": "Routine screening", "disclaimer": DISCLAIMER}


def evaluate_orads_cyst(simple_cyst: bool, menopausal_status: str, max_size_mm: float) -> Dict[str, Any]:
    if simple_cyst and menopausal_status == "premenopausal" and max_size_mm <= 30.0:
        return {"category": "O-RADS 1", "action": "Physiologic follicle - no follow-up", "disclaimer": DISCLAIMER}
    if simple_cyst and max_size_mm <= 50.0:
        action = "1-year ultrasound follow-up" if (menopausal_status == "postmenopausal" and max_size_mm > 30.0) else "No follow-up required"
        return {"category": "O-RADS 2", "action": action, "disclaimer": DISCLAIMER}
    return {"category": "O-RADS 3", "action": "Specialist US or MRI characterization", "disclaimer": DISCLAIMER}


def evaluate_lirads_observation(aphe: bool, size_mm: float, major_features_count: int) -> Dict[str, Any]:
    if aphe and size_mm >= 20.0 and major_features_count >= 1:
        return {"category": "LR-5", "action": "Definite HCC criteria met (non-diagnostic demo)", "disclaimer": DISCLAIMER}
    if aphe and 10.0 <= size_mm < 20.0 and major_features_count >= 2:
        return {"category": "LR-5", "action": "Definite HCC criteria met (non-diagnostic demo)", "disclaimer": DISCLAIMER}
    return {"category": "LR-4", "action": "Probable HCC - multidisciplinary review (demo)", "disclaimer": DISCLAIMER}


DISPATCH = {
    "TI-RADS": evaluate_tirads_nodule,
    "BI-RADS": evaluate_birads_descriptor,
    "O-RADS": evaluate_orads_cyst,
    "LI-RADS": evaluate_lirads_observation,
}


def run_benchmark(json_path: str) -> int:
    with open(json_path, "r", encoding="utf-8") as f:
        cases = json.load(f)
    passed = 0
    for c in cases:
        fn = DISPATCH[c["system"]]
        out = fn(**c["input"])
        ok = all(out.get(k) == v for k, v in c["expected"].items())
        status = "PASS" if ok else "FAIL"
        print(f"[{status}] {c['id']} ({c['system']}): {out['category']} -> {out['action']}")
        if ok:
            passed += 1
    print(f"\nSynthetic Benchmark Summary: {passed}/{len(cases)} passed | {DISCLAIMER}")
    return 0 if passed == len(cases) else 1


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=DISCLAIMER)
    parser.add_argument("--self-test", action="store_true", help="Run 15 synthetic Multi-RADS benchmark vectors")
    args = parser.parse_args()
    default_json = os.path.join(os.path.dirname(os.path.abspath(__file__)), "synthetic_rads_15_rules.json")
    sys.exit(run_benchmark(default_json))
