from dataclasses import dataclass
from enum import Enum
from pathlib import Path


class Severity(Enum):
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"


@dataclass
class Finding:
    file_path: Path
    line_number: int
    rule_id: str
    severity: Severity
    message: str
    snippet: str
