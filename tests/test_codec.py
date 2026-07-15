"""Smoke tests for codec."""
import unittest

from ecology_codec import codec


class TestModule(unittest.TestCase):
    def test_module_loads(self):
        self.assertTrue(hasattr(codec, '__doc__'))

    def test_public_api_exists(self):
        public = [n for n in dir(codec) if not n.startswith('_')]
        self.assertTrue(public)


if __name__ == "__main__":
    unittest.main()
