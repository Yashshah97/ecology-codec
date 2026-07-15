import unittest
from ecology_codec import core

class TestCoreFunctions(unittest.TestCase):
    def test_pack_version(self):
        self.assertEqual(core.pack_version(1), b'\x00\x00\x00\x01')

    def test_unpack_version(self):
        self.assertEqual(core.unpack_version(b'\x00\x00\x00\x01'), 1)

    def test_pack_data(self):
        data = {'a': 1, 'b': 2}
        packed = core.pack_data(1, data)
        unpacked = core.unpack_data(packed)
        self.assertEqual(unpacked[0], 1)
        self.assertEqual(unpacked[1], data)

    def test_unpack_data(self):
        data = {'a': 1, 'b': 2}
        packed = core.pack_data(1, data)
        unpacked = core.unpack_data(packed)
        self.assertEqual(unpacked[0], 1)
        self.assertEqual(unpacked[1], data)

if __name__ == '__main__':
    unittest.main()
