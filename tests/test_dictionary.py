import unittest
from src.dictionary import Dictionary

class TestDictionary(unittest.TestCase):

    def setUp(self):
        self.d = Dictionary()

    def test_add_and_lookup(self):
        self.d.newentry("Apple", "A fruit that grows on trees")
        self.assertEqual(self.d.look("Apple"), "A fruit that grows on trees")

    def test_missing_entry(self):
        self.assertEqual(self.d.look("Banana"), "Can't find entry for Banana")

    def test_overwrite_entry(self):
        self.d.newentry("Apple", "Fruit")
        self.d.newentry("Apple", "Red fruit")
        self.assertEqual(self.d.look("Apple"), "Red fruit")
