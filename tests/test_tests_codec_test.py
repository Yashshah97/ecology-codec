import unittest
from ecology_codec import tests_codec_test

class TestTestsCodecTest(unittest.TestCase):
    def test_encode_decode(self) -> None:
        data = b'Hello, World!'
        encoded_data = tests_codec_test.binary_codec.encode(data)
        decoded_data = tests_codec_test.binary_codec.decode(encoded_data)

        self.assertEqual(data, decoded_data)

    def test_versioning(self) -> None:
        data = b'Hello, World!'
        encoded_data_v1 = tests_codec_test.binary_codec.encode(data, version=1)
        encoded_data_v2 = tests_codec_test.binary_codec.encode(data, version=2)

        self.assertEqual(len(encoded_data_v1), 16)
        self.assertEqual(len(encoded_data_v2), 20)

    def test_invalid_version(self) -> None:
        data = b'Hello, World!'
        with self.assertRaises(ValueError):
            tests_codec_test.binary_codec.encode(data, version=3)

if __name__ == '__main__':
    unittest.main()
