"""Regression tests for the mathematical statement import boundary."""
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from interfaces import audit


class TestImports(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.register = self.root / "companions.md"
        self.register.write_text("**01 · `Test`** · [9bf982ee]\n")
        self.write("Statements/Test", "public import QS.Defs.Geometry")
        self.write("Defs/Geometry", "-- import QS.Proofs.Test\npublic import Mathlib.Data.Real.Basic")

    def write(self, module, body):
        path = self.root / f"QS/{module}.lean"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("module\n" + body + "\n")

    def snapshot(self):
        result, = audit(self.root, self.register)
        return result

    def test_changing_proof_preserves_interface(self):
        before = self.snapshot()
        self.assertEqual(len(before[2]), 2)
        self.assertEqual(before[-1], [])
        self.write("Proofs/Test", "import QS.Data.Certificate")
        self.write("Data/Certificate", "def table := [1, 2]")
        self.assertEqual(before, self.snapshot())
        self.write("Defs/Geometry", "def geometry := True")
        self.assertNotEqual(before[3], self.snapshot()[3])

    def test_transitive_data_import(self):
        self.write("Defs/Geometry", "import QS.Lib.Helper")
        self.write("Lib/Helper", "public import QS.Data.Certificate")
        self.assertIn("QS.Lib.Helper -> QS.Data.Certificate", self.snapshot()[-1][0])

    def test_missing_import(self):
        self.write("Defs/Geometry", "import QS.Defs.Missing")
        self.assertIn("missing module", self.snapshot()[-1][0])


if __name__ == "__main__":
    unittest.main()
