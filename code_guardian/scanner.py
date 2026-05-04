import re
from pathlib import Path

from code_guardian.crawler import Crawler
from code_guardian.models import Finding
from code_guardian.patterns import SCAN_RULES, ScanRule


SECRET_ASSIGNMENT_PATTERN = re.compile(
    r"\b(password|api_key|apikey|token)\s*=\s*(['\"])[^'\"]+\2",
    re.IGNORECASE,
)


class Scanner:
    """
    Scans text files with regex rules.

    The scanner only reads files as text. It does not execute code, save reports,
    or send anything to the network.
    """

    def __init__(
        self,
        crawler: Crawler | None = None,
        rules: list[ScanRule] | None = None,
    ) -> None:
        self.crawler = crawler or Crawler()
        self.rules = rules or SCAN_RULES

    def scan(self, root_path: Path) -> list[Finding]:
        findings: list[Finding] = []

        for file_path in self.crawler.find_files(root_path):
            text = self._read_text_safely(file_path)

            if text is None:
                continue

            findings.extend(self._scan_text(file_path, text))

        return findings

    def _read_text_safely(self, file_path: Path) -> str | None:
        try:
            return file_path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            return None

    def _scan_text(self, file_path: Path, text: str) -> list[Finding]:
        findings: list[Finding] = []

        for line_number, line in enumerate(text.splitlines(), start=1):
            for rule in self.rules:
                if not rule.pattern.search(line):
                    continue

                findings.append(
                    Finding(
                        file_path=file_path,
                        line_number=line_number,
                        rule_id=rule.rule_id,
                        severity=rule.severity,
                        message=rule.message,
                        snippet=self._mask_snippet(line.strip()),
                    )
                )

        return findings

    def _mask_snippet(self, snippet: str) -> str:
        return SECRET_ASSIGNMENT_PATTERN.sub(r'\1 = "***"', snippet)
