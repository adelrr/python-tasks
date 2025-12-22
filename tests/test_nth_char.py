import unittest
from src.nth_char import nth_char

class TestNthChar(unittest.TestCase):

    def test_example_case(self):
        self.assertEqual(nth_char(["yoda", "best", "has"]), "yes")


    def test_single_word(self):
        self.assertEqual(nth_char(["python"]), "p")


    def test_multiple_words(self):
        self.assertEqual(nth_char(["code", "wars", "kata", "test"]), "catt")


    def test_empty_array(self):
        self.assertEqual(nth_char([]), "")