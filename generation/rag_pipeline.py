print("Generate answer script started") 

from retrieval.reranker import retrieve_and_rerank  
from retrieval.hybrid_retriever import hybrid_search
from generation.prompt_template import build_prompt 
from generation.generator import generate_response 

def generate_answer(query): 
    # retrieve and rerank 
    docs = retrieve_and_rerank(query, final_k=7) 

    # build prompt 
    prompt = build_prompt(query, docs)

    # generate response 
    answer = generate_response(prompt)

    return answer, docs 

if __name__ == "__main__": 
    query = "Explain decoder only LLM"

    print("\nRunning RAG Pipeline...\n") 

    answer, docs = generate_answer(query)

    print("🧠 QUESTION:\n", query)

    print("\n🤖 ANSWER:\n")
    print(answer)

    print("\n📚 SOURCES:\n")
    for i, doc in enumerate(docs):
        print(f"{i+1}.", doc.metadata['title'])

print("Generate answer script ended")
