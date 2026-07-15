"""Smoke tests for tests_codec_test."""
import unittest

from ecology_codec import tests_codec_test


class TestModule(unittest.TestCase):
    def test_module_loads(self):
        self.assertTrue(hasattr(tests_codec_test, '__doc__'))

    def test_public_api_exists(self):
        public = [n for n in dir(tests_codec_test) if not n.startswith('_')]
        self.assertTrue(public)


if __name__ == "__main__":
    unittest.main()
