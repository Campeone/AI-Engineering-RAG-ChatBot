print("Embed_Store script started")

import os 
import openai
from dotenv import load_dotenv 

# from langchain_chroma import Chroma 
from langchain_community.vectorstores import Chroma 
from langchain_openai import OpenAIEmbeddings 


from ingestion.load_documents import load_documents 
from ingestion.chunk_documents import chunk_documents 


# OpenAI API Key
print("loading OpenAI API Key")
load_dotenv() 
#OPENAI_API_KEY = os.getenv("OPENAI_API_KEY") 

#OPENAI_API_KEY

#openai.api_key = OPENAI_API_KEY
print("loaded OpenAI API Key")

VectorDB_path = "Vectorstore" 

def create_vector_store(): 
    # load documents
    documents = load_documents()

    # chunk documents 
    chunks = chunk_documents(documents)

    # initialize embedding model 
    embedding_model = OpenAIEmbeddings(model="text-embedding-3-small")

    # create vector db and Save DB locally (persist DB)
    vector_store = Chroma.from_documents(
        documents = chunks, embedding=embedding_model, persist_directory= VectorDB_path
    )
    print("Vector database created successfully.")
    print(f"Stored {len(chunks)} chunks.") 

if __name__ == "__main__": 
    create_vector_store() 

print("Embed_Store script finished")