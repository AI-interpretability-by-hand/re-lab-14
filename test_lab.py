import math
import unittest
from lab import lab14


def same(value, expected):
    if isinstance(expected, (float, int)):
        if not math.isclose(value, expected, rel_tol=1e-9, abs_tol=1e-10):
            raise AssertionError(f"Observed {value}, expected {expected}")
    else:
        for x, y in zip(value, expected, strict=True):
            same(x, y)


class Chapter14(unittest.TestCase):
    def test_experiment(self):
        r = lab14(None)
        same(r['full']['loss'], .05)
        same(r['top_one']['error'], .025)
        same(r['gradient_error'], 0)
        same(r['updated_loss'] < .05, True)


if __name__ == "__main__":
    unittest.main()
