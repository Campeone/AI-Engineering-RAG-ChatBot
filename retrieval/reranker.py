print("reranker script started")

from sentence_transformers import CrossEncoder 
from retrieval.hybrid_retriever import hybrid_search 
from functools import lru_cache 

@lru_cache(maxsize=1)
def get_reranker(): 
    return CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2")

# load model
model = get_reranker()

def rerank_documents(query, documents, top_k=10): 
    # rerank documents using a cross rncoder

    # create query documents pairs 
    pairs = [(query, doc.page_content) for doc in documents] 

    # get relevance scores 
    scores = model.predict(pairs)

    #  attach scores to documents 
    doc_scores = list(zip(documents, scores)) 

    # sort by score (descending)
    ranked_docs = sorted(doc_scores, key=lambda x:x[1], reverse = True)

    # select top_k documents 
    top_docs = [doc for doc, score in ranked_docs[:top_k]]

    return top_docs 

def retrieve_and_rerank(query, final_k=7): 
    # Hybrid retrieval and reranking 

    retrieved_docs = hybrid_search(query, k=15) 

    rerank_docs = rerank_documents(query, retrieved_docs, top_k=final_k)

    return rerank_docs 

if __name__ == "__main__": 
    query = "What are embeddings?"

    results = hybrid_search(query)

    print("\nReranked Results:\n")

    for i, doc in enumerate(results): 
        print(f"\nResult {i+1}")
        print(doc.page_content)
        print("Source:", doc.metadata['title'])

print("reranker script ended")

