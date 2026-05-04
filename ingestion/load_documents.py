print("Load documents Script started") 

from langchain_community.document_loaders import PyMuPDFLoader, DirectoryLoader
from pathlib import Path

data_path = "./AI_pdf_files"

def load_documents():
    # Load all the PDF textbooks from the data directory. 
    loader = DirectoryLoader(path=data_path, glob="**/*.pdf", loader_cls=PyMuPDFLoader) 

    documents = loader.load()
    print(f"Loaded {len(documents)} pages from the textbooks") 

    return documents

if __name__ == "__main__": 
    docs =load_documents()

    # sample documents 
    print("\nSample Document:")
    print(docs[1000].page_content)
    print("\nSource:", docs[0].metadata['title'])

print("Load documents Script Finished")