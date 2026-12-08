import unittest

from issue_labels import normalize_labels


class NormalizeLabelsTests(unittest.TestCase):
    def test_cleans_and_deduplicates_labels_in_first_occurrence_order(self):
        labels = [" Bug ", "", "Bug", "bug", "  ", "  待 审  "]
        original = labels.copy()

        self.assertEqual(normalize_labels(labels), ["Bug", "bug", "待 审"])
        self.assertEqual(labels, original)

    def test_empty_input_returns_new_list(self):
        labels = []
        result = normalize_labels(labels)

        self.assertEqual(result, [])
        self.assertIsNot(result, labels)

    def test_all_whitespace_returns_empty_list(self):
        self.assertEqual(normalize_labels([" ", "\t", "\n", " \t\n "]), [])

    def test_strips_tabs_and_newlines_and_preserves_internal_whitespace(self):
        labels = ["\tZulu\n", "\nAlpha  Beta\t", "Zulu", "Alpha Beta"]

        self.assertEqual(
            normalize_labels(labels), ["Zulu", "Alpha  Beta", "Alpha Beta"]
        )
