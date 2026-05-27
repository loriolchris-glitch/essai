import unittest

from wordcount import count_words


class CountWordsTests(unittest.TestCase):
    def test_simple_sentence(self):
        self.assertEqual(count_words("hello world"), 2)

    def test_extra_whitespace(self):
        self.assertEqual(count_words("  hello   world  "), 2)

    def test_empty_string(self):
        self.assertEqual(count_words(""), 0)

    def test_whitespace_only(self):
        self.assertEqual(count_words("   \t\n  "), 0)


if __name__ == "__main__":
    unittest.main()
