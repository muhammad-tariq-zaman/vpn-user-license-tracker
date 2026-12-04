import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import unittest
from main import load_groups, status


class TestVpnUserLicenseTracker(unittest.TestCase):
    def test_over_above_100(self):
        self.assertEqual(status(104), "OVER")

    def test_exactly_100_is_near_limit_not_over(self):
        self.assertEqual(status(100), "NEAR LIMIT")

    def test_near_limit_at_90(self):
        self.assertEqual(status(90), "NEAR LIMIT")
        self.assertEqual(status(93), "NEAR LIMIT")

    def test_ok_below_90(self):
        self.assertEqual(status(89), "OK")
        self.assertEqual(status(60), "OK")

    def test_groups_sorted_highest_use_first(self):
        import tempfile
        with tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False) as f:
            f.write("group,licenses_purchased,licenses_used\n"
                    "Low,100,10\nHigh,50,52\nMid,20,18\n")
            path = f.name
        groups, _ = load_groups(path)
        ordered = [g["group"] for g in sorted(groups, key=lambda g: -g["percent"])]
        self.assertEqual(ordered, ["High", "Mid", "Low"])
        os.unlink(path)

    def test_zero_purchased_group_skipped(self):
        import tempfile
        with tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False) as f:
            f.write("group,licenses_purchased,licenses_used\nA,0,5\nB,10,5\n")
            path = f.name
        groups, skipped = load_groups(path)
        self.assertEqual(len(groups), 1)
        self.assertEqual(skipped, 1)
        os.unlink(path)


if __name__ == "__main__":
    unittest.main()
