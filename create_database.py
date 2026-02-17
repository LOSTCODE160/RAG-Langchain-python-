from langchain_community.document_loaders import DirectoryLoader, PyPDFLoader
DATA_PATH = "Data/books"
def load_documents():
    loader = DirectoryLoader(DATA_PATH, glob="*.pdf", loader_cls=PyPDFLoader)
    documents = loader.load()
    return documents
text_splitter=RecursiveCharacterTextSplitter(
    chunk_size=1000, 
    chunk_overlap=500,
    length_function=len,
    add_start_index=True
    )
chunks=text_splitter.split_documents(load_documents())
#sfj