print("hybrid search script started")

from retrieval.vector_search import get_vector_store
from retrieval.bm25_search import get_bm25_retriever 

def hybrid_search(query, k=10):
    # perform hybrid retrieval using vector search and BM25 
    vector_store = get_vector_store()
    
    # Vector search
    retriever = vector_store.as_retriever(search_type="mmr", search_kwargs={"k": 10, "fetch_k": 50})
    # results = vector_store.similarity_search(query=query, k=k)
    vector_results = retriever.invoke(query) 

    # BM25 search 
    bm25_retriever = get_bm25_retriever()
    bm25_results = bm25_retriever.invoke(query)

    # Merge results 
    combined_results = vector_results + bm25_results 

    # Deduplicate 
    unique_docs = {}
    for doc in combined_results: 
        unique_docs[doc.page_content] = doc 

    merged_results = list(unique_docs.values()) 

    final_results = merged_results[:k]

    return final_results 

if __name__ == "__main__": 
    query = "What are the functions of vector database?"

    results = hybrid_search(query)

    print("\nTop Retrieved Chunks:\n")

    for i, doc in enumerate(results): 
        print(f"\nResult {i+1}")
        print(doc.page_content)
        print("Source:", doc.metadata['source'])

print("hybrid search script ended")