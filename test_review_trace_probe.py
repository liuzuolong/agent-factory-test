import unittest

from review_trace_probe import is_full, normalize_tag


class ReviewTraceProbeTests(unittest.TestCase):
    def test_is_full_below_limit(self):
        self.assertIs(is_full(2, 3), False)

    def test_is_full_above_limit(self):
        self.assertIs(is_full(4, 3), True)

    def test_normalize_tag_lowercases_unpadded_text(self):
        self.assertEqual(normalize_tag("AbC"), "abc")
