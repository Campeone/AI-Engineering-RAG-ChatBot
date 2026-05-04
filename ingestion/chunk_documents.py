print("chunk document Script Started") 

from langchain_text_splitters import RecursiveCharacterTextSplitter 
from ingestion.load_documents import load_documents

def chunk_documents(documents): 
    # split documents into smaller chunks for embedding. 
    text_splitter = RecursiveCharacterTextSplitter(chunk_size = 1000, chunk_overlap = 150, separators = ["\n\n", "\n", " ", ""]) 

    chunks = text_splitter.split_documents(documents) 
    print(f"Created {len(chunks)} chunks.") 

    return chunks 

if __name__ == "__main__":
    docs = load_documents()
    chunks = chunk_documents(docs)
    
    print("\nSample Chunk:\n")
    print(chunks[150].page_content[:500])
    print("\nSource:", chunks[150].metadata['title'])

print("chunk document Script Finished")
