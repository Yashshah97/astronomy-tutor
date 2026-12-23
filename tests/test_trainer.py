"""Smoke tests for trainer."""
import unittest

from astronomy_tutor import trainer


class TestModule(unittest.TestCase):
    def test_module_loads(self):
        self.assertTrue(hasattr(trainer, '__doc__'))

    def test_public_api_exists(self):
        public = [n for n in dir(trainer) if not n.startswith('_')]
        self.assertTrue(public)


if __name__ == "__main__":
    unittest.main()
