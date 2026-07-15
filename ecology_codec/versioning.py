"""
Versioning system for Ecology Binary Codec.

This module defines the versioning system used by the codec. It is responsible
for storing and retrieving the current version of the serialization format.
"""

class Version:
    """Represents a version of the serialization format."""

    def __init__(self, major, minor):
        """
        Initializes a new version.

        :param int major: The major version number.
        :param int minor: The minor version number.
        """
        self.major = major
        self.minor = minor

    @classmethod
    def from_bytes(cls, data):
        """Creates a version from serialized bytes."""
        major, minor = struct.unpack('!HH', data)
        return cls(major, minor)

    def to_bytes(self):
        """Serializes the version into bytes."""
        return struct.pack('!HH', self.major, self.minor)

    def __repr__(self):
        return f"Version({self.major}, {self.minor})"


class Versioning:
    """
    Manages the serialization format's version.

    This class is responsible for storing and retrieving the current version
    of the serialization format.
    """

    def __init__(self, initial_version=None):
        """
        Initializes a new version manager.

        :param Version initial_version: The initial version to use (optional).
        """
        self._version = initial_version or Version(0, 1)

    @property
    def current(self):
        """Gets the current version."""
        return self._version

    def increment_major(self):
        """Increments the major version number."""
        self._version = Version(self._version.major + 1, 0)

    def increment_minor(self):
        """Increments the minor version number."""
        self._version = Version(self._version.major, self._version.minor + 1)


import struct
