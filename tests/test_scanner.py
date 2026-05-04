from pathlib import Path

from code_guardian.scanner import Scanner


class FakeCrawler:
    def __init__(self, files: list[Path]) -> None:
        self.files = files

    def find_files(self, root_path: Path) -> list[Path]:
        return self.files


def test_scanner_finds_dangerous_functions_and_weak_hashes(tmp_path: Path) -> None:
    project_dir = tmp_path / "project"
    project_dir.mkdir()

    file_path = project_dir / "main.py"
    file_path.write_text(
        "\n".join(
            [
                "value = eval(fake_input)",
                "exec(fake_code)",
                "hashlib.md5(fake_data)",
                "hashlib.sha1(fake_data)",
            ]
        ),
        encoding="utf-8",
    )

    scanner = Scanner()
    findings = scanner.scan(project_dir)
    rule_ids = {finding.rule_id for finding in findings}

    assert "dangerous-eval" in rule_ids
    assert "dangerous-exec" in rule_ids
    assert "weak-hash-md5" in rule_ids
    assert "weak-hash-sha1" in rule_ids


def test_scanner_masks_secret_values_in_snippets(tmp_path: Path) -> None:
    project_dir = tmp_path / "project"
    project_dir.mkdir()

    file_path = project_dir / "settings.py"
    file_path.write_text(
        "\n".join(
            [
                'password = "fake_password"',
                'api_key = "fake_api_key"',
                'token = "fake_token"',
            ]
        ),
        encoding="utf-8",
    )

    scanner = Scanner()
    findings = scanner.scan(project_dir)
    snippets = [finding.snippet for finding in findings]

    assert 'password = "***"' in snippets
    assert 'api_key = "***"' in snippets
    assert 'token = "***"' in snippets
    assert "fake_password" not in " ".join(snippets)
    assert "fake_api_key" not in " ".join(snippets)
    assert "fake_token" not in " ".join(snippets)


def test_scanner_ignores_read_errors(tmp_path: Path) -> None:
    project_dir = tmp_path / "project"
    project_dir.mkdir()

    scanner = Scanner(crawler=FakeCrawler([project_dir]))

    assert scanner.scan(project_dir) == []


def test_scanner_does_not_execute_scanned_code(tmp_path: Path) -> None:
    project_dir = tmp_path / "project"
    project_dir.mkdir()

    marker_file = project_dir / "marker.txt"
    file_path = project_dir / "main.py"
    file_path.write_text(
        (
            "from pathlib import Path\n"
            f"Path({str(marker_file)!r}).write_text('executed')\n"
            "value = eval(fake_input)\n"
        ),
        encoding="utf-8",
    )

    scanner = Scanner()
    findings = scanner.scan(project_dir)

    assert len(findings) == 1
    assert findings[0].rule_id == "dangerous-eval"
    assert not marker_file.exists()
