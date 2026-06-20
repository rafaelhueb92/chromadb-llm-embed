import os
from services import collection, openai_ef

def load_documents_generator(directory_path: str):
    """
    Generator that yields documents from txt files in directory
    """
    print(" Loading Documents from directory ")
    for file_name in os.listdir(directory_path):
        if file_name.endswith(".txt"):
            with open(os.path.join(directory_path, file_name)) as file:
                yield {"id": file_name, "text": file.read()}


def split_text_generator(text: str, chunk_size: int = 1000, chunk_overlap: int = 20):
    """
    Generator that yields text chunks
    Args:
        text (str): Text to split
        chunk_size (int): Size of each chunk
        chunk_overlap (int): Overlap between consecutive chunks
    """
    start = 0
    while start < len(text):
        end = start + chunk_size
        yield text[start:end]
        start = end - chunk_overlap


def get_embedding_function(embedding_func):
    """
    Dependency injection wrapper for embedding function
    """
    def embed(text: str):
        return embedding_func([text])[0]
    return embed


def process_documents_with_embeddings(document_generator, chunk_size: int = 1000):
    """
    Generator that yields documents with chunks and embeddings
    """
    embed_fn = get_embedding_function(openai_ef)
    
    for doc in document_generator:
        print(f" Processing document: {doc['id']}")
        for i, chunk in enumerate(split_text_generator(doc["text"], chunk_size=chunk_size)):
            print(f" Generating embedding for chunk {i} of {doc['id']}")
            yield {
                "id": f"{doc['id']}_chunk_{i}",
                "text": chunk,
                "embedding": embed_fn(chunk)
            }


def embed_documents(directory_path: str = "./data", chunk_size: int = 1000):
    """
    Load documents, chunk them, generate embeddings, and insert into database
    """
    document_gen = load_documents_generator(directory_path)
    doc_count = 0
    
    for doc_with_embedding in process_documents_with_embeddings(document_gen, chunk_size):
        print(f" Inserting chunk: {doc_with_embedding['id']}")
        collection.upsert(
            ids=[doc_with_embedding["id"]],
            documents=[doc_with_embedding["text"]],
            embeddings=[doc_with_embedding["embedding"]]
        )
        doc_count += 1
    
    print(f"\n Successfully embedded and inserted {doc_count} chunks into the database")


if __name__ == "__main__":
    embed_documents()