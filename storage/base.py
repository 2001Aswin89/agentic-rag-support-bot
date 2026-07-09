from abc import ABC, abstractmethod


class StorageService(ABC):

    @abstractmethod
    def get_document(self, document_name: str) -> str:
        pass