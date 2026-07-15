"""
Main domain logic and public entry points for the Ecology Binary Codec.

This module provides functions to serialize and deserialize data in a compact binary format,
with built-in versioning.
"""

import struct
from typing import Any, Dict, List, Tuple

def pack_version(version: int) -> bytes:
    """
    Pack a version number into a 4-byte big-endian integer.

    :param version: The version number to pack.
    :return: A 4-byte big-endian binary representation of the version number.
    """
    return struct.pack('>I', version)

def unpack_version(data: bytes) -> int:
    """
    Unpack a 4-byte big-endian integer from a binary data stream.

    :param data: The binary data containing the packed version number.
    :return: The unpacked version number as an integer.
    """
    return struct.unpack('>I', data)[0]

def pack_data(version: int, data: Dict[str, Any]) -> bytes:
    """
    Pack a dictionary of data into a compact binary format.

    :param version: The version number to include in the packed data.
    :param data: A dictionary of key-value pairs to serialize.
    :return: A binary representation of the serialized data.
    """
    # Serialize each item in the dictionary
    items = [(key, value) for key, value in data.items()]
    
    # Pack the version number and items into a single binary stream
    return pack_version(version) + struct.pack('>I', len(items)) + b''.join(
        struct.pack('>I', len(key.encode('utf-8'))) + key.encode('utf-8') +
        struct.pack('>I', len(str(value).encode('utf-8'))) + str(value).encode('utf-8')
        for key, value in items
    )

def unpack_data(data: bytes) -> Tuple[int, Dict[str, Any]]:
    """
    Unpack a compact binary format into a dictionary of data.

    :param data: A binary representation of the serialized data.
    :return: A tuple containing the version number and an unserialized dictionary.
    """
    # Unpack the version number
    version = unpack_version(data[:4])
    
    # Skip past the packed version number
    data = data[4:]
    
    # Unpack the length of the items list
    item_count = struct.unpack('>I', data[:4])[0]
    data = data[4:]
    
    # Unpack each item in the dictionary
    items = []
    for _ in range(item_count):
        key_length = struct.unpack('>I', data[:4])[0]
        value_length = struct.unpack('>I', data[key_length+4:key_length+8])[0]
        key = data[4:key_length].decode('utf-8')
        value = data[key_length+8:key_length+8+value_length].decode('utf-8')
        items.append((key, value))
        data = data[key_length+8+value_length:]
    
    # Return the version number and unserialized dictionary
    return version, dict(items)
