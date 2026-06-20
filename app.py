from pathlib import Path
from services import collection,client
from embed import embed_documents

model_answer = "gpt-3.5-turbo"

def verify_data_embedded() -> bool:
    try:
        count = collection.count()
        if count > 0:
            print(f"Data verified: {count} documents found in collection")
            return True
        else:
            print("Warning: No documents found in collection. Data may not be embedded.")
            return False
    except Exception as e:
        print(f"Error verifying embedded data: {e}")
        return False

def measure_chunks(chunks: list[str]) -> dict:
    if not chunks:
        return {"count": 0, "total_chars": 0, "avg_chars": 0, "max_chars": 0, "min_chars": 0, "chunks": []}
    
    chunk_sizes = [len(chunk) for chunk in chunks]
    return {
        "count": len(chunks),
        "total_chars": sum(chunk_sizes),
        "avg_chars": sum(chunk_sizes) / len(chunks),
        "max_chars": max(chunk_sizes),
        "min_chars": min(chunk_sizes),
        "chunks": chunk_sizes
    }

def query_documents(question, n_results=2) -> list[str]:
    results = collection.query(query_texts=question,n_results=n_results)

    relevant_chunks = [doc for sublist in results["documents"] for doc in sublist]

    return relevant_chunks

def generate_response(question:str, relevant_chunks:list[str]) -> str:
    context = "\n\n".join(relevant_chunks)
    prompt = (
        "You are an assistent for question-answering tasks. You will have to pontually " 
        "answer any doubt about the recipes."
        "If you don't know say that you don't know or anything not related with recipes answer that you just answer about recipes."
        "\n\nContext:\n" + context + "\n\Question:\n" + question
    )

    response = client.chat.completions.create(
        model=model_answer,
        messages=[
            {
                "role":"system",
                "content": prompt
            },
                {
                "role":"user",
                "content": question
            },
        ]
    )

    answer = response.choices[0].message
    return answer

if __name__ == "__main__":

    if not verify_data_embedded():
        embed_documents()
    
    question = "How much of cool time in chocolate cake?"

    print(f"Question: {question}")

    print(" Getting relevant Chunks ")

    relevant_chunks = query_documents(question)

    chunk_metrics = measure_chunks(relevant_chunks)
    print(f"Chunks: {chunk_metrics['count']}")
    print(f"Total size: {chunk_metrics['total_chars']} characters")
    print(f"Average: {chunk_metrics['avg_chars']:.0f} chars per chunk")
    print(f"Range: {chunk_metrics['min_chars']} - {chunk_metrics['max_chars']} chars")

    print(" Generating Answer ")

    answer = generate_response(question=question,relevant_chunks=relevant_chunks)

    print(answer.content)