from pathlib import Path
from typing import Protocol

from devflow.shared.errors import ClientError


class StoryStore(Protocol):
    def save(self, work_item_id: int, filename: str, content: str) -> Path: ...

    def exists(self, work_item_id: int, filename: str) -> bool: ...


class FileStoryStore:
    """Saves story documents in `<root>/<work item id>/<filename>` (UTF-8)."""

    def __init__(self, root: Path) -> None:
        self._root = root

    def exists(self, work_item_id: int, filename: str) -> bool:
        return (self._root / str(work_item_id) / filename).exists()

    def save(self, work_item_id: int, filename: str, content: str) -> Path:
        folder = self._root / str(work_item_id)
        path = folder / filename
        try:
            folder.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
        except OSError as exc:
            raise ClientError(f"Could not write {path}: {exc}") from exc
        return path
