from chromadb.utils.embedding_functions import DefaultEmbeddingFunction

default_ef = DefaultEmbeddingFunction()

name = "Rafael"

emb = default_ef(name)

if __name__ == "__main__":
    print(emb)
