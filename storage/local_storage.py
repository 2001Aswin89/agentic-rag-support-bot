from pathlib import Path

from storage.base import StorageService


class LocalStorage(StorageService):

    def __init__(self, base_path: str = "documents"):
        self.base_path = Path(base_path)

    def get_document(self, document_name: str) -> str:

        file_path = self.base_path / document_name

        with open(
            file_path,
            "r",
            encoding="utf-8"
        ) as file:
            return file.read()