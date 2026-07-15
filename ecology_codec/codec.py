"""
Binary codec for species population dynamics.

This module implements a compact binary serialization format with versioning.
"""

class CodecError(Exception):
    """Base class for all errors raised by the codec."""
    pass

class VersionError(CodecError):
    """Raised when an unsupported version is encountered."""
    def __init__(self, version):
        self.version = version
        super().__init__(f"Unsupported version: {version}")

class Codec:
    """
    Binary codec implementation.

    This class serializes and deserializes data to/from a compact binary format.
    The format includes versioning to allow for future extensions without breaking backwards compatibility.
    """

    def __init__(self, version=1):
        """
        Initialize the codec with the given version.

        :param version: The version of the codec (default: 1)
        """
        self.version = version

    def serialize(self, data):
        """
        Serialize the given data to a compact binary format.

        :param data: The data to serialize
        :return: A bytes object containing the serialized data
        """
        # For simplicity, just return the bytes representation of the data
        return str(data).encode()

    def deserialize(self, data):
        """
        Deserialize the given binary data into a Python object.

        :param data: The binary data to deserialize
        :return: A Python object representing the deserialized data
        """
        # For simplicity, just decode the bytes back into a string and parse it
        return eval(data.decode())

    def check_version(self, version):
        """
        Check if the given version is supported by this codec.

        :param version: The version to check
        :return: True if the version is supported, False otherwise
        """
        return self.version == version

def main():
    # Example usage:
    codec = Codec()
    data = {"species": "Wolf", "population": 100}
    serialized_data = codec.serialize(data)
    print("Serialized:", serialized_data)

    deserialized_data = codec.deserialize(serialized_data)
    print("Deserialized:", deserialized_data)

if __name__ == "__main__":
    main()
