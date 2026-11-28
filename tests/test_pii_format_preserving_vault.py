import unittest
from pii_format_preserving_vault import PiiSurrogateVault


class TestPiiFormatPreservingVault(unittest.TestCase):
    def test_deterministic_surrogates_and_lossless_rehydrate(self):
        v = PiiSurrogateVault()
        src = "Send invoice to alice@acme.com and cc alice@acme.com from 10.0.0.5 with sk-secret12345678"
        masked = v.redact(src)
        self.assertNotIn("alice@acme.com", masked)
        self.assertNotIn("10.0.0.5", masked)
        self.assertNotIn("sk-secret12345678", masked)
        # Same entity gets same surrogate
        self.assertEqual(masked.count("user_1@redacted.local"), 2)
        self.assertEqual(v.rehydrate(masked), src)


if __name__ == "__main__":
    unittest.main()
