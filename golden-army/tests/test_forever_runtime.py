import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

SOURCE = Path(__file__).resolve().parents[1] / "GoldenArmy_Eternal_Runtime_v3_Forever.py"
SPEC = importlib.util.spec_from_file_location("golden_forever", SOURCE)
ENGINE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ENGINE)

class ForeverRuntimeTests(unittest.TestCase):
    def test_rejects_odd_yuv420_dimensions(self):
        with tempfile.TemporaryDirectory() as td:
            with self.assertRaises(ValueError):
                ENGINE.ForeverEngine(Path(td), 65, 64, 1, 1, 1, 18)

    def test_rejects_invalid_fps(self):
        with tempfile.TemporaryDirectory() as td:
            with self.assertRaises(ValueError):
                ENGINE.ForeverEngine(Path(td), 64, 64, 0, 1, 1, 18)

    def test_empty_store_recovers_genesis_state(self):
        with tempfile.TemporaryDirectory() as td:
            engine = ENGINE.ForeverEngine(Path(td), 64, 64, 1, 1, 1, 18)
            self.assertEqual(engine.state.iteration, 0)
            self.assertEqual(engine.state.logical_time, 0.0)

    def test_corrupt_ledger_is_rejected(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            engine = ENGINE.ForeverEngine(root, 64, 64, 1, 1, 1, 18)
            (root / "ledger/segments.jsonl").write_text('{"broken":true}\n', encoding="utf-8")
            with self.assertRaises((KeyError, RuntimeError)):
                ENGINE.ForeverEngine(root, 64, 64, 1, 1, 1, 18)

if __name__ == "__main__":
    unittest.main()
