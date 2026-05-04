print("Vector search script started")

import os
import openai
from dotenv import load_dotenv 

from functools import lru_cache
from langchain_openai import OpenAIEmbeddings 
from langchain_chroma import Chroma 

VectorDB_path = "Vectorstore" 

print("loading OpenAI API Key")
load_dotenv() 

# OPENAI_API_KEY = os.getenv("OPENAI_API_KEY") 

# openai.api_key = OPENAI_API_KEY
@lru_cache(maxsize=1)
def get_vector_store(): 
    # load the existing vector database 

    embedding_model = OpenAIEmbeddings(api_key=os.getenv("OPENAI_API_KEY"), model = "text-embedding-3-large", dimensions=1536)

    vector_store = Chroma(
        embedding_function=embedding_model, persist_directory=VectorDB_path
    ) 
    return vector_store 

def search_vector_store(query, k=4): 
    # perform similarity search in the vector database 

    vector_store =get_vector_store() 

    retriever = vector_store.as_retriever(search_type="mmr", search_kwargs={"k": 10, "fetch_k": 50})
    # retriever = vector_store.as_retriever(search_type="similarity", search_kwargs={"k": 10})
    # results = vector_store.similarity_search(query=query, k=k)
    results = retriever.invoke(query)
    return results 

if __name__ == "__main__": 
    query = "Explain decoder only LLM"

    results = search_vector_store(query)

    print("\nTop Retrieved Chunks:\n")

    for i, doc in enumerate(results): 
        print(f"\nResult {i+1}")
        print(doc.page_content)
        print("Source:", doc.metadata['title'])

print("Vector search script ended")