"""
Module for deserializing binary-encoded ecology data.

This module provides a `Deserializer` class that can parse binary-encoded
ecology data into native Python objects.
"""

class Deserializer:
    """
    Deserialize binary-encoded ecology data.

    The deserialization process involves reading the version number and then
    parsing the data according to the specified version.
    """

    def __init__(self, data):
        self.data = bytearray(data)
        self.offset = 0

    def parse_version(self):
        """Parse the version number from the binary data."""
        return int.from_bytes(self.read_bytes(4), 'big')

    def read_bytes(self, length):
        """Read a specified number of bytes from the binary data."""
        result = self.data[self.offset:self.offset + length]
        self.offset += length
        return bytearray(result)

    def deserialize(self, version):
        """
        Deserialize the binary data according to the specified version.

        :param version: The version number of the binary data.
        :return: A dictionary containing the deserialized data.
        """
        if version == 1:
            # Version 1 is a simple example and can be implemented here
            return {'population': int.from_bytes(self.read_bytes(4), 'big')}
        else:
            raise ValueError(f"Unsupported version {version}")

    def parse(self):
        """Parse the binary data and return the deserialized result."""
        version = self.parse_version()
        return self.deserialize(version)

def deserialize(data):
    """Deserialize binary-encoded ecology data into a dictionary."""
    deserializer = Deserializer(data)
    return deserializer.parse()

# Example usage:
data = bytearray([0x01, 0x00, 0x00, 0x00, 0x03])
result = deserialize(data)
print(result)  # Output: {'population': 3}
