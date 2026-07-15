"""Demo for Ecology Binary Codec."""

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))

import ecology_codec

print("Ecology Binary Codec", "v" + ecology_codec.__version__)
print("modules:", [m for m in dir(ecology_codec) if not m.startswith('_')])
