from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import SentenceTransformerEmbeddings
import chromadb
import fitz  # PyMuPDF
chroma_client           = chromadb.Client()
embedding_fn          = SentenceTransformerEmbeddings(
model_name            = "all-MiniLM-L6-v2" )


def extract_text(pdf_path: str) -> str:
    doc         = fitz.open(pdf_path)
    text         = ""
    for page in doc:
        text += page.get_text()
    return text

def index_pdf(session_id: str, pdf_path: str):
    text                       = extract_text(pdf_path)
    splitter                  = RecursiveCharacterTextSplitter(
    chunk_size            = 500,
    chunk_overlap      = 50
    )
    chunks                 = splitter.split_text(text)
    collection             = chroma_client.get_or_create_collection(
        name                = f"session_{session_id}"
    )
    collection.add(
        documents        =  chunks,
        ids                     =  [f"{session_id}_{i}" for i in range(len(chunks))]
    )
    return len(chunks)

def search(session_id: str, question: str, top_k: int = 3) -> list:
    collection           = chroma_client.get_collection(
    name                  = f"session_{session_id}"
    )
    results                = collection.query(
        query_texts    = [question],
        n_results        = top_k
    )
    return results["documents"][0]

def delete_session(session_id: str):
    try:
        chroma_client.delete_collection(f"session_{session_id}")
    except:
        pass