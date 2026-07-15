"""
Unit tests for binary codec implementation.

This module contains unit tests for the ecology_codec.binary_codec module.
"""

import io
import struct
from typing import Tuple

def test_encode_decode() -> None:
    """
    Test encoding and decoding of a single value.
    """
    data = b'Hello, World!'
    encoded_data = binary_codec.encode(data)
    decoded_data = binary_codec.decode(encoded_data)

    assert data == decoded_data

def test_versioning() -> None:
    """
    Test versioning of the codec.
    """
    data = b'Hello, World!'
    encoded_data_v1 = binary_codec.encode(data, version=1)
    encoded_data_v2 = binary_codec.encode(data, version=2)

    assert len(encoded_data_v1) == 16
    assert len(encoded_data_v2) == 20

def test_invalid_version() -> None:
    """
    Test invalid version.
    """
    data = b'Hello, World!'
    with pytest.raises(ValueError):
        binary_codec.encode(data, version=3)

def test_decode_invalid_data() -> None:
    """
    Test decoding of invalid data.
    """
    with pytest.raises(struct.error):
        binary_codec.decode(b'\x00\x01\x02')

class TestBinaryCodec:
    def test_encode(self) -> None:
        data = b'Hello, World!'
        encoded_data = self.binary_codec.encode(data)
        assert len(encoded_data) == 16

    def test_decode(self) -> None:
        data = b'Hello, World!'
        encoded_data = self.binary_codec.encode(data)
        decoded_data = self.binary_codec.decode(encoded_data)
        assert data == decoded_data

    def test_versioning(self) -> None:
        data = b'Hello, World!'
        encoded_data_v1 = self.binary_codec.encode(data, version=1)
        encoded_data_v2 = self.binary_codec.encode(data, version=2)

        assert len(encoded_data_v1) == 16
        assert len(encoded_data_v2) == 20

    def test_invalid_version(self) -> None:
        data = b'Hello, World!'
        with pytest.raises(ValueError):
            self.binary_codec.encode(data, version=3)
