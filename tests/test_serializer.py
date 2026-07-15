"""Smoke tests for serializer."""
import unittest

from ecology_codec import serializer


class TestModule(unittest.TestCase):
    def test_module_loads(self):
        self.assertTrue(hasattr(serializer, '__doc__'))

    def test_public_api_exists(self):
        public = [n for n in dir(serializer) if not n.startswith('_')]
        self.assertTrue(public)


if __name__ == "__main__":
    unittest.main()
