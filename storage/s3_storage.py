from storage.base import StorageService


class S3Storage(StorageService):

    def get_document(
        self,
        document_name: str
    ) -> str:
        raise NotImplementedError(
            "S3 implementation will be added in a later phase."
        )