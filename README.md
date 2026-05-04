# Code Guardian

Code Guardian is a local-only Python CLI tool for static security analysis.

It scans local project files and reports suspicious patterns such as:

- hardcoded passwords;
- API keys;
- tokens;
- usage of `eval()`;
- usage of `exec()`;
- weak hashing algorithms such as MD5 and SHA1.

## Safety

Code Guardian is designed to be safe and local:

- it does not send files to the internet;
- it does not execute scanned code;
- it does not store discovered secrets;
- it masks suspicious secrets in output;
- it skips large files;
- it ignores `.git`, `.venv`, `node_modules`, `__pycache__`, and cache folders.

## Installation

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Scan the current directory:

```bash
python -m code_guardian.cli .
```

Scan another directory:

```bash
python -m code_guardian.cli path/to/project
```

## Development

Run tests:

```bash
python -m pytest
```

## Example findings

Code Guardian can report findings like:

- `HIGH` — hardcoded password, token, API key, `eval()`, `exec()`;
- `MEDIUM` — weak hashing such as MD5 or SHA1.

## Status

This project is in early development.