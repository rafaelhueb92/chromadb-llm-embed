import os
from dotenv import load_dotenv
import chromadb
from openai import OpenAI
from chromadb.utils.embedding_functions import OpenAIEmbeddingFunction

load_dotenv()

openai_key = os.getenv("OPEN_API_KEY")
model_name = "text-embedding-3-small"

print(" Loading openai keys ", f"***{openai_key[-4:]}")

openai_ef = OpenAIEmbeddingFunction(
    api_key=openai_key, model_name=model_name
)

client = OpenAI(
    api_key=openai_key
)

print(" Creating ChromaDB ")

chroma_client = chromadb.PersistentClient(path="./db/chroma_persist")
collection_name = "document_qa_collection"
collection = chroma_client.get_or_create_collection(name=collection_name, embedding_function=openai_ef)
