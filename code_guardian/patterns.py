import re
from dataclasses import dataclass

from code_guardian.models import Severity


@dataclass
class ScanRule:
    rule_id: str
    name: str
    pattern: re.Pattern[str]
    severity: Severity
    message: str


SCAN_RULES: list[ScanRule] = [
    ScanRule(
        rule_id="dangerous-eval",
        name="eval() usage",
        pattern=re.compile(r"\beval\s*\("),
        severity=Severity.HIGH,
        message="Avoid eval(); it can run unsafe code.",
    ),
    ScanRule(
        rule_id="dangerous-exec",
        name="exec() usage",
        pattern=re.compile(r"\bexec\s*\("),
        severity=Severity.HIGH,
        message="Avoid exec(); it can run unsafe code.",
    ),
    ScanRule(
        rule_id="weak-hash-md5",
        name="hashlib.md5() usage",
        pattern=re.compile(r"\bhashlib\.md5\s*\("),
        severity=Severity.MEDIUM,
        message="MD5 is weak for security-sensitive hashing.",
    ),
    ScanRule(
        rule_id="weak-hash-sha1",
        name="hashlib.sha1() usage",
        pattern=re.compile(r"\bhashlib\.sha1\s*\("),
        severity=Severity.MEDIUM,
        message="SHA1 is weak for security-sensitive hashing.",
    ),
    ScanRule(
        rule_id="hardcoded-password",
        name="password assignment",
        pattern=re.compile(r"\bpassword\s*=\s*['\"][^'\"]+['\"]", re.IGNORECASE),
        severity=Severity.HIGH,
        message="Do not hardcode passwords in source code.",
    ),
    ScanRule(
        rule_id="hardcoded-api-key",
        name="api key assignment",
        pattern=re.compile(r"\b(api_key|apikey)\s*=\s*['\"][^'\"]+['\"]", re.IGNORECASE),
        severity=Severity.HIGH,
        message="Do not hardcode API keys in source code.",
    ),
    ScanRule(
        rule_id="hardcoded-token",
        name="token assignment",
        pattern=re.compile(r"\btoken\s*=\s*['\"][^'\"]+['\"]", re.IGNORECASE),
        severity=Severity.HIGH,
        message="Do not hardcode tokens in source code.",
    ),
]
