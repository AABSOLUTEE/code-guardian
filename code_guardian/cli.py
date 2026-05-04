import argparse
from pathlib import Path

from code_guardian.crawler import Crawler, DEFAULT_MAX_FILE_SIZE_BYTES
from code_guardian.reporter import Reporter
from code_guardian.scanner import Scanner


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Scan a local folder for common security issues.",
    )
    parser.add_argument(
        "path",
        type=Path,
        help="Folder to scan.",
    )
    parser.add_argument(
        "--max-file-size",
        type=int,
        default=DEFAULT_MAX_FILE_SIZE_BYTES,
        help="Maximum file size to scan in bytes.",
    )
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    crawler = Crawler(max_file_size_bytes=args.max_file_size)
    scanner = Scanner(crawler=crawler)
    reporter = Reporter()

    try:
        findings = scanner.scan(args.path)
    except ValueError as error:
        parser.error(str(error))

    reporter.print_findings(findings)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
