import chromadb
from sentence_transformers import SentenceTransformer

from storage.local_storage import LocalStorage

CHROMA_PATH = "chroma_db"
COLLECTION_NAME = "policy_documents"
DOCUMENT_NAME = "ecommerce_policy.txt"


def chunk_text(text: str, chunk_size: int = 300, overlap: int = 50) -> list[str]:
    words = text.split()
    chunks = []

    start = 0

    while start < len(words):
        end = start + chunk_size
        chunk = " ".join(words[start:end])
        chunks.append(chunk)
        start = end - overlap

    return chunks


def index_policy_document() -> None:
    storage = LocalStorage()
    document_text = storage.get_document(DOCUMENT_NAME)

    chunks = chunk_text(document_text)

    embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

    client = chromadb.PersistentClient(path=CHROMA_PATH)

    collection = client.get_or_create_collection(
        name=COLLECTION_NAME
    )

    embeddings = embedding_model.encode(chunks).tolist()

    ids = [f"policy_chunk_{index}" for index in range(len(chunks))]

    collection.upsert(
        ids=ids,
        documents=chunks,
        embeddings=embeddings,
    )

    print(f"Indexed {len(chunks)} chunks into ChromaDB.")


if __name__ == "__main__":
    index_policy_document()