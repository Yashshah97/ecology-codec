import unittest
from ecology_codec import codec

class TestCodec(unittest.TestCase):

    def test_version_error(self):
        with self.assertRaises(codec.VersionError) as e:
            codec.Codec(version=2)
        self.assertEqual(e.exception.version, 2)

    def test_check_version(self):
        codec = codec.Codec()
        self.assertTrue(codec.check_version(1))
        self.assertFalse(codec.check_version(2))

    def test_serialize_deserialize(self):
        codec = codec.Codec()
        data = {"species": "Wolf", "population": 100}
        serialized_data = codec.serialize(data)
        deserialized_data = codec.deserialize(serialized_data)
        self.assertEqual(deserialized_data, data)

if __name__ == "__main__":
    unittest.main()
