import unittest
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from olympbot.engine import ema, rsi, generate_signal

class EngineTests(unittest.TestCase):
    def test_ema(self):
        self.assertAlmostEqual(ema([1, 2, 3, 4, 5], 3), 4.0)

    def test_rsi_rising(self):
        self.assertEqual(rsi(list(range(1, 20)), 14), 100.0)

    def test_short_series_waits(self):
        self.assertEqual(generate_signal([100 + i for i in range(20)]).signal, "WAIT")

    def test_flat_series_waits(self):
        self.assertEqual(generate_signal([100.0] * 60).signal, "WAIT")

if __name__ == "__main__":
    unittest.main()
