import unittest
from ecology_codec import serializer

class TestSerializer(unittest.TestCase):

    def test_serialize(self):
        s = serializer.Serializer()
        obj = {'a': 1, 'b': 2.5}
        data = s.serialize(obj)
        self.assertEqual(data[:4], b'\x01\x00\x00\x00')  # version number
        self.assertEqual(len(data), 24)  # key-value pairs are serialized as strings and integers

    def test_deserialize(self):
        s = serializer.Serializer()
        data = b'\x01\x00\x00\x00' + b'a\x00\x00\x00\x05' + b'b\x00\x00\x00\x10d'
        obj = s.deserialize(data)
        self.assertEqual(obj, {'a': 5, 'b': 2.5})

    def test_deserialize_invalid_data(self):
        s = serializer.Serializer()
        data = b'\x01\x00\x00\x00' + b'a\x00\x00\x00\x05'
        with self.assertRaises(serializer.SerializationError):
            s.deserialize(data)

if __name__ == '__main__':
    unittest.main()
