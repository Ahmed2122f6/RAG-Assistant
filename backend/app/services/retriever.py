from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS


VECTOR_PATH = "data/vectorstore"


def load_vectorstore():

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    vectorstore = FAISS.load_local(
        VECTOR_PATH,
        embeddings,
        allow_dangerous_deserialization=True
    )

    return vectorstore


def search_knowledge_base(question):

    vectorstore = load_vectorstore()

    results = vectorstore.similarity_search(
        question,
        k=3
    )

    return results

if __name__ == "__main__":

    question = "What is machine learning?"

    docs = search_knowledge_base(question)

    print("Number of results:", len(docs))

    for doc in docs:
        print("=" * 50)
        print(doc.metadata)
        print(doc.page_content[:500])