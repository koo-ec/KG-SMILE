import unittest

import kg_smile
import XGRAG


class TestPackageMetadata(unittest.TestCase):
    def test_kg_smile_exposes_version(self):
        self.assertIsInstance(kg_smile.__version__, str)
        self.assertTrue(kg_smile.__version__)

    def test_xgrag_exposes_version(self):
        self.assertIsInstance(XGRAG.__version__, str)
        self.assertTrue(XGRAG.__version__)
