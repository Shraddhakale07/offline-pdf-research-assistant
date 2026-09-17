from langchain_chroma import Chroma


def create_vector_store(chunks, embeddings):
    vector_store = Chroma.from_texts(
        texts=chunks,
        embedding=embeddings,
        persist_directory="chroma_db"
    )
from langchain_chroma import Chroma


def create_vector_store(chunks, embeddings, collection_name):
    vector_store = Chroma(
        collection_name=collection_name,
        embedding_function=embeddings,
        persist_directory="chroma_db"
    )

    vector_store.add_texts(chunks)

    return vector_store
    