from pathlib import Path

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS


DATA_PATH = Path("data/documents")
VECTOR_PATH = "data/vectorstore"


def load_documents():
    documents = []

    pdf_files = DATA_PATH.glob("*.pdf")

    for pdf in pdf_files:
        loader = PyPDFLoader(str(pdf))
        documents.extend(loader.load())

    return documents


def create_vectorstore(documents):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100
    )

    chunks = splitter.split_documents(documents)

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    vectorstore = FAISS.from_documents(
        chunks,
        embeddings
    )

    vectorstore.save_local(VECTOR_PATH)

    print(f"Created {len(chunks)} chunks")
    print("Vector store saved")


if __name__ == "__main__":

    docs = load_documents()

    print(f"Loaded {len(docs)} pages")

    if len(docs) == 0:
        print("No PDF files found")
    else:
        create_vectorstore(docs)