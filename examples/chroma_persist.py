import chromadb
from chromadb.utils.embedding_functions import DefaultEmbeddingFunction

default_ef = DefaultEmbeddingFunction()

croma_client = chromadb.PersistentClient(path="./db/chroma_persist")

collection = croma_client.get_or_create_collection(
    "my_story", embedding_function=default_ef
)

documents = [
    {"id": "1", "text": "This is the first document."},
    {"id": "2", "text": "This is the second document."},
    {"id": "3", "text": "This is the third document."},
    {"id": "4", "text": "Microsoft is a tech company that develop solutions"},
]

for doc in documents:
    collection.upsert(ids=doc["id"], documents=[doc["text"]])

query = "Age of the Earth"

results = collection.query(query_texts=[query], n_results=2)

for idx, document in enumerate(results["documents"][0]):
    doc_id = results["ids"][0][idx]
    distance = results["distances"][0][idx]
    print(
        f" For query: {query}, \n Found simlar document: {document} (id: {doc_id} distance: {distance})"
    )
