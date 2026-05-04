import re

from rich.console import Console
from rich.table import Table

from code_guardian.models import Finding


SECRET_VALUE_PATTERN = re.compile(
    r"\b(password|api_key|apikey|token)\s*=\s*(['\"])[^'\"]+\2",
    re.IGNORECASE,
)


class Reporter:
    def __init__(self, console: Console | None = None) -> None:
        self.console = console or Console()

    def print_findings(self, findings: list[Finding]) -> None:
        if not findings:
            self.console.print("No security findings found.")
            return

        table = Table(title="Code Guardian Findings")
        table.add_column("Severity")
        table.add_column("File")
        table.add_column("Line", justify="right")
        table.add_column("Rule")
        table.add_column("Message")
        table.add_column("Snippet")

        for finding in findings:
            table.add_row(
                finding.severity.value,
                str(finding.file_path),
                str(finding.line_number),
                finding.rule_id,
                finding.message,
                self._mask_snippet(finding.snippet),
            )

        self.console.print(table)

    def _mask_snippet(self, snippet: str) -> str:
        return SECRET_VALUE_PATTERN.sub(r'\1 = "***"', snippet)
