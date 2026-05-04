# Code Guardian

Code Guardian is a local-only static security scanner for Python projects.

It scans local files and reports possible security issues such as:

- hardcoded secrets;
- API keys;
- passwords;
- usage of `eval()`;
- usage of `exec()`;
- weak hashing algorithms such as MD5 and SHA1.

## Safety

Code Guardian is designed to be local and safe:

- it does not send files to the internet;
- it does not execute scanned code;
- it does not store discovered secrets;
- it skips large files;
- it ignores `.git`, `.venv`, `node_modules`, `__pycache__`, and cache folders.

## Status

This project is in early development.

## Usage

```bash
code-guardian ./path/to/project