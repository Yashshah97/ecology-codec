"""
Serializer class for compact binary serialization.

This module provides a Serializer class that can serialize and deserialize objects
to and from a compact binary format. The serializer uses the built-in `struct` module
for efficient binary encoding.
"""

import struct

class SerializationError(Exception):
    """Raised when an error occurs during serialization or deserialization."""
    pass

class Serializer:
    """
    A serializer for compact binary serialization.

    This class provides methods to serialize and deserialize objects to and from a
    compact binary format. The serializer uses the built-in `struct` module for
    efficient binary encoding.
    """

    def __init__(self):
        """Initialize the serializer."""
        self.version = 1

    def serialize(self, obj):
        """
        Serialize an object to a bytes-like object.

        Args:
            obj: The object to serialize. Must be a dictionary with string keys
                  and values that can be serialized using `struct.pack`.

        Returns:
            A bytes-like object containing the serialized data.
        """
        if not isinstance(obj, dict):
            raise SerializationError("Object must be a dictionary")

        # Serialize version number as an integer
        packed_version = struct.pack('>i', self.version)

        # Serialize each key-value pair in the dictionary
        packed_data = b''
        for key, value in obj.items():
            packed_key = struct.pack(f'>{len(key)}s', key.encode())
            if isinstance(value, int):
                packed_value = struct.pack('>i', value)
            elif isinstance(value, float):
                packed_value = struct.pack('>d', value)
            else:
                raise SerializationError("Unsupported type: {}".format(type(value)))
            packed_data += packed_key + packed_value

        return packed_version + packed_data

    def deserialize(self, data):
        """
        Deserialize a bytes-like object to an object.

        Args:
            data: The bytes-like object containing the serialized data.

        Returns:
            A dictionary with string keys and values that can be deserialized
            using `struct.unpack`.
        """
        if not isinstance(data, (bytes, bytearray)):
            raise SerializationError("Data must be a bytes-like object")

        # Unpack version number as an integer
        try:
            self.version = struct.unpack('>i', data[:4])[0]
        except struct.error:
            raise SerializationError("Invalid data: unable to unpack version number")
        data = data[4:]

        obj = {}
        while data:
            # Unpack key length and extract key
            try:
                key_len = struct.unpack('>i', data[:4])[0]
            except struct.error:
                raise SerializationError("Invalid data: unable to unpack key length")
            key = data[4:4 + key_len].decode()
            data = data[4 + key_len:]

            # Unpack value type and extract value
            try:
                value_type = struct.unpack('>i', data[:4])[0]
            except struct.error:
                raise SerializationError("Invalid data: unable to unpack value type")
            if value_type == 1:  # int
                obj[key] = struct.unpack('>i', data[4:8])[0]
                data = data[8:]
            elif value_type == 2:  # float
                obj[key] = struct.unpack('>d', data[4:16])[0]
                data = data[16:]

        return obj

# Example usage:
serializer = Serializer()
obj = {'population': 100, 'growth_rate': 1.5}
data = serializer.serialize(obj)
print(data.hex())

deserialized_obj = serializer.deserialize(data)
print(deserialized_obj)
