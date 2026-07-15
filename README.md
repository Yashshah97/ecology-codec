# Ecology Binary Codec

This project provides a lightweight binary codec for encoding and decoding data related to species population dynamics, allowing for efficient storage and transmission of ecological datasets while maintaining flexibility through versioning capabilities. Built entirely in pure Python, the Ecology Binary Codec is designed to be easily integrated into existing projects. With comprehensive tests and documentation, this library aims to streamline the process of working with complex ecological data.

## What makes it unique

Combines species population dynamics with a compact binary serialization format with versioning — a niche where few ready-made tools exist.

## Features

- **`ecology_codec/codec.py`** — Binary codec implementation
- **`ecology_codec/versioning.py`** — Versioning system for serialization format
- **`ecology_codec/serializer.py`** — Serializer class for compact binary serialization
- **`ecology_codec/deserializer.py`** — Deserializer class for parsing serialized data
- **`ecology_codec/tests_codec_test.py`** — Unit tests for binary codec implementation
- **`ecology_codec/core.py`** — main domain logic and public entry points

## Tech stack

- **Python 3** — pure standard library, **zero external dependencies**
- **unittest** for the test suite (6/6 module suites passing)
- Local-first: no network calls, no API keys, runs anywhere Python runs

## How to run

```bash
git clone https://github.com/Yashshah97/ecology-codec.git
cd ecology-codec

# run the demo
python3 examples/demo.py

# run the tests
python3 -m unittest discover -s tests -t .
```

No installation step is needed — there is nothing to `pip install`.

## Project structure

```
ecology-codec/
├── ecology_codec/
│   ├── codec.py
│   ├── versioning.py
│   ├── serializer.py
│   ├── deserializer.py
│   ├── tests_codec_test.py
│   ├── core.py
├── tests/               # unittest suite (verified passing)
├── examples/demo.py     # runnable demo (verified)
├── docs/
└── README.md
```

See [docs/PLAN.md](docs/PLAN.md) for the architecture and
[docs/usage.md](docs/usage.md) for API notes.

## About

Domain: **ecology** · Archetype: **codec** ·
Built autonomously by JARVIS on 2026-07-15. MIT licensed.
