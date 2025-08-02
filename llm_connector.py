from fastapi import UploadFile, Form,File, APIRouter
from pdf_procedure import extract_text
from utils import chunk_text
from embedding_engine import embed_chunks, build_faiss_index
from sentence_transformers import SentenceTransformer
from retriever import retrieve_chunks
router = APIRouter()
@router.post("/ask")
async def ask_question(pdf: UploadFile = File(...), question: str = Form(...)):
    print("Got a request!")
    print("Filename:", UploadFile.filename)
    print("Question:", question)
    pdf_bytes = await pdf.read()
    
    # Step 1: Extract text from PDF
    text = extract_text(pdf_bytes)  # OR use fitz.open(stream=pdf_bytes, filetype="pdf")

    # Step 2: Chunk the text
    chunks = chunk_text(text)

    # Step 3: Embed the chunks
    embeddings = embed_chunks(chunks)

    # Step 4: Build FAISS index
    index = build_faiss_index(embeddings)

    # Step 5: Retrieve relevant chunks
    model = SentenceTransformer('all-MiniLM-L6-v2')  # or any model you prefer
    top_chunks = retrieve_chunks(question,model, index, chunks)

    # Step 6: Join top chunks and return
    answer = "\n\n".join(top_chunks)
    return {"answer": answer}