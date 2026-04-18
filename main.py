import os
from dotenv import load_dotenv

from langchain_community.document_loaders import TextLoader, PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

load_dotenv()

# STEP 1: Load documents
def load_docs():
    docs = []
    for file in os.listdir("data"):
        from langchain_community.document_loaders import TextLoader, PyPDFLoader

def load_docs():
    docs = []
    for file in os.listdir("data"):
        print("Reading file:", file)
        path = os.path.join("data", file)

        if file.endswith(".txt"):
            loader = TextLoader(path)
            docs.extend(loader.load())

        elif file.endswith(".pdf"):
            loader = PyPDFLoader(path)
            docs.extend(loader.load())

    return docs

# STEP 2: Split into chunks
def split_docs(docs):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=300,
        chunk_overlap=50
    )
    return splitter.split_documents(docs)

# STEP 3: Create vector DB
def create_db(chunks):
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    db = FAISS.from_documents(chunks, embeddings)
    db.save_local("faiss_index")

# STEP 4: Load DB
def load_db():
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    return FAISS.load_local("faiss_index", embeddings, allow_dangerous_deserialization=True)

# STEP 5: Ask questions
def ask(db):
    while True:
        q = input("\nAsk question (or exit): ")

        if q.lower() == "exit":
            break

        docs = db.similarity_search(q, k=2)

        print("\nAnswer:")
        combined = " ".join([d.page_content for d in docs])
        print(combined)

        print("\nSources:")
        for d in docs:
            print(d.metadata)

# MAIN
print("1. Index")
print("2. Ask")

choice = input("Enter: ")

if choice == "1":
    docs = load_docs()
    print("Loaded docs:", len(docs))
    chunks = split_docs(docs)
    create_db(chunks)
    print("Indexing done!")

elif choice == "2":
    db = load_db()
    ask(db)