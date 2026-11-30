from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import ChatOllama


VECTOR_STORE_PATH = "data/vectorstore"


embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)


vectorstore = FAISS.load_local(
    VECTOR_STORE_PATH,
    embeddings,
    allow_dangerous_deserialization=True
)


retriever = vectorstore.as_retriever(
    search_kwargs={
        "k": 5
    }
)


llm = ChatOllama(
    model="llama3.2",
    temperature=0
)


prompt = ChatPromptTemplate.from_template(
    """
    You are a customer support assistant.

    Answer the question using ONLY the provided context.

    Return the complete sentence containing the answer from the context.
Keep the wording exactly as it appears.

    Do not add any information.
    Do not guess.

    Context:
    {context}

    Question:
    {question}

    Answer:
    """
)


def ask_question(question):

    docs = retriever.invoke(question)

    context = "\n\n".join(
        doc.page_content
        for doc in docs
    )

    final_prompt = prompt.format(
        context=context,
        question=question
    )

    response = llm.invoke(final_prompt)

    return response.content