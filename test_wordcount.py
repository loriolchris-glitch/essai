import unittest

from wordcount import count_words


class CountWordsTests(unittest.TestCase):
    def test_simple_sentence(self):
        self.assertEqual(count_words("hello world"), 2)

    def test_extra_whitespace(self):
        self.assertEqual(count_words("  hello   world  "), 2)


if __name__ == "__main__":
    unittest.main()
