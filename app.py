import chromadb
from chroma_emb import emb

chromadb_client = chromadb.Client()

collection_name = "test_collection"

collection = chromadb_client.get_or_create_collection(
    name=collection_name, embedding_function=emb
)

documents = [
    {"id": "1", "text": "This is the first document."},
    {"id": "2", "text": "This is the second document."},
    {"id": "3", "text": "This is the third document."},
]

print("Including documents")

for doc in documents:
    collection.add(ids=doc["id"], documents=doc["text"])

query = "This is the first document."

print("Searching for documents with query:", query)

results = collection.query(query_texts=[query], n_results=2)

for idx, document in enumerate(results["documents"][0]):
    doc_id = results["ids"][0][idx]
    distance = results["distances"][0][idx]
    print(
        f" For query: {query}, \n Found simlar document: {document} (id: {doc_id} distance: {distance})"
    )
