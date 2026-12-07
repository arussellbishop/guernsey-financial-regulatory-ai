import unittest
from src.provenance import sha256_bytes, integrity_matches
class ProvenanceTests(unittest.TestCase):
    def test_integrity(self):
        digest = sha256_bytes(b"synthetic")
        self.assertTrue(integrity_matches(b"synthetic",digest))
        self.assertFalse(integrity_matches(b"changed",digest))
