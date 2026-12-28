# CyberGuard Toolkit
[![CyberGuard Tests](https://github.com/ayooaboooo-sudo/CyberGuard-Toolkit/actions/workflows/python-tests.yml/badge.svg)](https://github.com/ayooaboooo-sudo/CyberGuard-Toolkit/actions/workflows/python-tests.yml)
![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Version](https://img.shields.io/badge/Version-v0.1.0-orange)

An early-stage, open-source educational toolkit for local defensive security. Built with Python 3.10+ and the standard library. No third-party packages required.

## Quick start

Open a terminal in this folder:

```sh
python cyberguard.py --help
python cyberguard.py password
python cyberguard.py hash README.md
python cyberguard.py generate --length 24
python -m unittest discover -s tests -v
```

Use `py` instead of `python` on Windows if needed.

## Features

- Password composition checks (not a guarantee of security; use sample passwords).
- SHA-256 file hashing and comparison against a trusted digest (`--expected DIGEST`).
- Random password generation using Python's `secrets` module. Generated passwords appear on screen; avoid recording or sharing them.

## Status

Initial learning release. No adoption or download statistics are claimed. Planned: local log analysis, more tests and a graphical interface.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) and [learning guide](docs/learning.md). Use only files and systems you own or have permission to examine. Never commit passwords or personal information.

## License

MIT. Replace the copyright placeholder in LICENSE with your name before publishing.
