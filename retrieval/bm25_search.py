print("BM25 search script started")

from functools import lru_cache 
from langchain_community.retrievers import BM25Retriever 

from ingestion.load_documents import load_documents 
from ingestion.chunk_documents import chunk_documents 

@lru_cache(maxsize=1)
def get_bm25_retriever(): 
    # create a bm25 retriever 

    documents = load_documents()
    chunks = chunk_documents(documents)

    bm25_retriever = BM25Retriever.from_documents(chunks)

    bm25_retriever.k = 10

    return bm25_retriever

def bm25_search(query): 
    # perform bm25 retrieval 

    retriever = get_bm25_retriever()

    results = retriever.invoke(query)

    return results 

if __name__ == "__main__": 
    query = "What are the functions of vector database?"

    results = bm25_search(query)

    print("\nTop Retrieved Chunks:\n")

    for i, doc in enumerate(results): 
        print(f"\nResult {i+1}")
        print(doc.page_content)
        print("Source:", doc.metadata['title'])

print("BM25 search script ended")