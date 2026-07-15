import unittest
from ecology_codec import versioning

class TestVersioning(unittest.TestCase):

    def test_version_init(self):
        v = versioning.Version(1, 2)
        self.assertEqual(v.major, 1)
        self.assertEqual(v.minor, 2)

    def test_version_from_bytes(self):
        data = b'\x00\x01\x02\x03'
        v = versioning.Version.from_bytes(data)
        self.assertEqual(v.major, 0)
        self.assertEqual(v.minor, 257)

    def test_version_to_bytes(self):
        v = versioning.Version(1, 2)
        data = v.to_bytes()
        self.assertEqual(data, b'\x01\x00\x02\x00')

    def test_versioning_init(self):
        v = versioning.Versioning(versioning.Version(1, 2))
        self.assertEqual(v.current.major, 1)
        self.assertEqual(v.current.minor, 2)

    def test_versioning_increment_major(self):
        v = versioning.Versioning()
        v.increment_major()
        self.assertEqual(v.current.major, 1)
        self.assertEqual(v.current.minor, 0)

    def test_versioning_increment_minor(self):
        v = versioning.Versioning(versioning.Version(1, 2))
        v.increment_minor()
        self.assertEqual(v.current.major, 1)
        self.assertEqual(v.current.minor, 3)


if __name__ == '__main__':
    unittest.main()
