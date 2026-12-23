"""Smoke tests for flashcards."""
import unittest

from astronomy_tutor import flashcards


class TestModule(unittest.TestCase):
    def test_module_loads(self):
        self.assertTrue(hasattr(flashcards, '__doc__'))

    def test_public_api_exists(self):
        public = [n for n in dir(flashcards) if not n.startswith('_')]
        self.assertTrue(public)


if __name__ == "__main__":
    unittest.main()
