from pathlib import Path


DEFAULT_EXCLUDED_DIRS = {
    ".git",
    ".agents",
    ".venv",
    "venv",
    "env",
    "node_modules",
    "__pycache__",
    ".pytest_cache",
    ".ruff_cache",
    ".mypy_cache",
    "dist",
    "build",
}

DEFAULT_ALLOWED_EXTENSIONS = {
    ".py",
    ".env",
    ".json",
}

DEFAULT_MAX_FILE_SIZE_BYTES = 1_000_000


class Crawler:
    """
    Finds files that should be scanned by Code Guardian.

    Safety principles:
    - Does not read file contents.
    - Does not execute files.
    - Does not send anything to the network.
    - Skips large files.
    """

    def __init__(
        self,
        excluded_dirs: set[str] | None = None,
        allowed_extensions: set[str] | None = None,
        max_file_size_bytes: int = DEFAULT_MAX_FILE_SIZE_BYTES,
    ) -> None:
        self.excluded_dirs = excluded_dirs or DEFAULT_EXCLUDED_DIRS
        self.allowed_extensions = allowed_extensions or DEFAULT_ALLOWED_EXTENSIONS
        self.max_file_size_bytes = max_file_size_bytes

    def find_files(self, root_path: Path) -> list[Path]:
        """
        Recursively finds files suitable for scanning.

        Args:
            root_path: Directory to scan.

        Returns:
            A list of file paths.

        Raises:
            ValueError: If root_path does not exist or is not a directory.
        """
        root_path = root_path.resolve()

        if not root_path.exists():
            raise ValueError(f"Path does not exist: {root_path}")

        if not root_path.is_dir():
            raise ValueError(f"Path is not a directory: {root_path}")

        found_files: list[Path] = []

        for path in root_path.rglob("*"):
            if self._should_skip_path(path):
                continue

            if not path.is_file():
                continue

            if not self._has_allowed_extension(path):
                continue

            if self._is_too_large(path):
                continue

            found_files.append(path)

        return found_files

    def _should_skip_path(self, path: Path) -> bool:
        return any(part in self.excluded_dirs for part in path.parts)

    def _has_allowed_extension(self, path: Path) -> bool:
        if path.name == ".env":
            return True

        return path.suffix.lower() in self.allowed_extensions

    def _is_too_large(self, path: Path) -> bool:
        try:
            return path.stat().st_size > self.max_file_size_bytes
        except OSError:
            return True
