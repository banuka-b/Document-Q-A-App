from langchain_text_splitters import RecursiveCharacterTextSplitter
import chromadb
import fitz  # PyMuPDF
# Creates an in-memory ChromaDB instance — acts as our vector database connection
chroma_client = chromadb.Client()


def extract_text(pdf_path: str) -> str:
    # Opens a PDF file and extracts all text from every page into a single string
    doc         = fitz.open(pdf_path)
    text         = ""
    for page in doc:
        text += page.get_text()
    return text

def index_pdf(session_id: str, pdf_path: str):
    # Takes a PDF path, splits its text into 500-char chunks and stores
    # them in an isolated ChromaDB collection named after the session ID
    text                      = extract_text(pdf_path)
    splitter                 = RecursiveCharacterTextSplitter(
    chunk_size           = 500,
    chunk_overlap     = 50
    )
    chunks                  = splitter.split_text(text)
    collection              = chroma_client.get_or_create_collection(
    name                    = f"session_{session_id}"
    )
    collection.add(
    documents           = chunks,
    ids                         = [f"{session_id}_{i}" for i in range(len(chunks))]
    )
    return len(chunks)

def search(session_id: str, question: str, top_k: int = 3) -> list:
    # Searches the user's ChromaDB collection for the top 3 chunks
    # most semantically similar to the user's question
    collection          = chroma_client.get_collection(
    name                 = f"session_{session_id}"
    )
    results               = collection.query(
    query_texts       = [question],
     n_results          = top_k
    )
    return results["documents"][0]

def delete_session(session_id: str):
    # Deletes the user's ChromaDB collection to free up memory
    # after their session ends — silently ignores if already deleted
    try:
        chroma_client.delete_collection(f"session_{session_id}")
    except:
        pass