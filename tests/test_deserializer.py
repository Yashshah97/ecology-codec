import unittest
from ecology_codec import deserializer

class TestDeserializer(unittest.TestCase):
    def test_deserialize_version_1(self):
        data = bytearray([0x01, 0x00, 0x00, 0x00, 0x03])
        result = deserializer.deserialize(data)
        self.assertEqual(result, {'population': 3})

    def test_deserialize_unsupported_version(self):
        data = bytearray([0xFF, 0xFF, 0xFF, 0xFF, 0x01])
        with self.assertRaises(ValueError):
            deserializer.deserialize(data)

if __name__ == '__main__':
    unittest.main()
