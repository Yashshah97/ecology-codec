"""Smoke tests for deserializer."""
import unittest

from ecology_codec import deserializer


class TestModule(unittest.TestCase):
    def test_module_loads(self):
        self.assertTrue(hasattr(deserializer, '__doc__'))

    def test_public_api_exists(self):
        public = [n for n in dir(deserializer) if not n.startswith('_')]
        self.assertTrue(public)


if __name__ == "__main__":
    unittest.main()
