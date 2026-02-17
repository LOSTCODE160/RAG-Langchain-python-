from langchain_community.document_loaders import DirectoryLoader, PyPDFLoader
DATA_PATH = "Data/books"
def load_documents():
    loader = DirectoryLoader(DATA_PATH, glob="*.pdf", loader_cls=PyPDFLoader)
    documents = loader.load()
    return documents