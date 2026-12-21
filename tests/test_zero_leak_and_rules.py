import json
import os
import re
import unittest

import rads_tool_calling_demo as demo

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class TestMedGemmaRadsDemo(unittest.TestCase):
    def test_15_synthetic_rules_pass(self):
        path = os.path.join(ROOT, "synthetic_rads_15_rules.json")
        with open(path, "r", encoding="utf-8") as f:
            cases = json.load(f)
        self.assertEqual(len(cases), 15, "Open-core demo must expose exactly 15 synthetic rules.")
        for c in cases:
            self.assertTrue(c["id"].startswith("SYN-"), f"Non-synthetic ID detected: {c['id']}")
            out = demo.DISPATCH[c["system"]](**c["input"])
            for k, v in c["expected"].items():
                self.assertEqual(out[k], v, f"Mismatch on {c['id']} field {k}")

    def test_zero_phi_and_regulatory_disclaimer(self):
        readme_path = os.path.join(ROOT, "README.md")
        with open(readme_path, "r", encoding="utf-8") as f:
            readme = f.read()
        self.assertGreaterEqual(readme.lower().count("not a medical device"), 2)
        phi_or_private_net = re.compile(
            r"(\b(?:172\.(?:1[6-9]|2\d|3[01])|192\.168)\.\d{1,3}\.\d{1,3}\b|\b\d{3}-\d{7}-\d\b|patient_name|mrn\s*:)",
            re.I,
        )
        for dirpath, _, filenames in os.walk(ROOT):
            for fn in filenames:
                if fn == "test_zero_leak_and_rules.py":
                    continue
                if fn.endswith((".py", ".md", ".json")):
                    full = os.path.join(dirpath, fn)
                    with open(full, "r", encoding="utf-8") as fh:
                        txt = fh.read()
                    self.assertIsNone(phi_or_private_net.search(txt), f"Zero-PHI/network pattern violation in {fn}")


if __name__ == "__main__":
    unittest.main()
