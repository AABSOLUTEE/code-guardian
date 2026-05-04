from pathlib import Path

import pytest

from code_guardian.crawler import Crawler


def test_crawler_finds_allowed_files(tmp_path: Path) -> None:
    project_dir = tmp_path / "project"
    project_dir.mkdir()

    py_file = project_dir / "main.py"
    env_file = project_dir / ".env"
    json_file = project_dir / "config.json"
    txt_file = project_dir / "notes.txt"

    py_file.write_text("print('hello')", encoding="utf-8")
    env_file.write_text("API_KEY=fake_api_key_for_test", encoding="utf-8")
    json_file.write_text('{"debug": true}', encoding="utf-8")
    txt_file.write_text("not scanned", encoding="utf-8")

    crawler = Crawler()
    files = crawler.find_files(project_dir)

    assert py_file in files
    assert env_file in files
    assert json_file in files
    assert txt_file not in files


def test_crawler_ignores_excluded_directories(tmp_path: Path) -> None:
    project_dir = tmp_path / "project"
    project_dir.mkdir()

    git_dir = project_dir / ".git"
    venv_dir = project_dir / ".venv"
    node_modules_dir = project_dir / "node_modules"
    pycache_dir = project_dir / "__pycache__"

    git_dir.mkdir()
    venv_dir.mkdir()
    node_modules_dir.mkdir()
    pycache_dir.mkdir()

    git_file = git_dir / "config.py"
    venv_file = venv_dir / "package.py"
    node_file = node_modules_dir / "index.py"
    cache_file = pycache_dir / "cached.py"

    git_file.write_text("SECRET = 'fake'", encoding="utf-8")
    venv_file.write_text("SECRET = 'fake'", encoding="utf-8")
    node_file.write_text("SECRET = 'fake'", encoding="utf-8")
    cache_file.write_text("SECRET = 'fake'", encoding="utf-8")

    crawler = Crawler()
    files = crawler.find_files(project_dir)

    assert git_file not in files
    assert venv_file not in files
    assert node_file not in files
    assert cache_file not in files


def test_crawler_skips_large_files(tmp_path: Path) -> None:
    project_dir = tmp_path / "project"
    project_dir.mkdir()

    small_file = project_dir / "small.py"
    large_file = project_dir / "large.json"

    small_file.write_text("print('small')", encoding="utf-8")
    large_file.write_text("x" * 100, encoding="utf-8")

    crawler = Crawler(max_file_size_bytes=10)
    files = crawler.find_files(project_dir)

    assert small_file not in files
    assert large_file not in files


def test_crawler_raises_error_for_missing_path(tmp_path: Path) -> None:
    missing_path = tmp_path / "missing"

    crawler = Crawler()

    with pytest.raises(ValueError):
        crawler.find_files(missing_path)


def test_crawler_raises_error_for_file_instead_of_directory(
    tmp_path: Path,
) -> None:
    file_path = tmp_path / "file.py"
    file_path.write_text("print('hello')", encoding="utf-8")

    crawler = Crawler()

    with pytest.raises(ValueError):
        crawler.find_files(file_path)


def test_crawler_ignores_agents_directory(tmp_path: Path) -> None:
    project_dir = tmp_path / "project"
    project_dir.mkdir()

    agents_dir = project_dir / ".agents"
    agents_dir.mkdir()

    agent_file = agents_dir / "example.py"
    agent_file.write_text('password = "fake_password_for_test"', encoding="utf-8")

    crawler = Crawler()
    files = crawler.find_files(project_dir)

    assert agent_file not in files
