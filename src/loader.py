from langchain_community.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from src.config import CHUNK_SIZE, CHUNK_OVERLAP

def load_policies(files):
    all_docs = []

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP
    )

    for file in files:
        loader = PyPDFLoader(file["path"])
        docs = loader.load()

        chunks = splitter.split_documents(docs)

        for chunk in chunks:
            chunk.metadata["tenant_id"] = file["tenant_id"]
            chunk.metadata["version"] = file["version"]
            chunk.metadata["source"] = file["path"]

        all_docs.extend(chunks)

    return all_docs