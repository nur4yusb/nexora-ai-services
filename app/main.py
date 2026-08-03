import os
import shutil
from typing import List
from fastapi import FastAPI, APIRouter, File, UploadFile, HTTPException, status
from pydantic import BaseModel
from pypdf import PdfReader
import chromadb
import ollama

# 1. Ana FastAPI Uygulaması
app = FastAPI(
    title="Nexora Desktop AI Service",
    version="1.0.0",
    openapi_version="3.1.0"
)

router = APIRouter(prefix="/api/v1/documents", tags=["Documents"])

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

ALLOWED_EXTENSIONS = {".pdf", ".txt"}

# 2. Vektör Veritabanı (ChromaDB) Yapılandırması
chroma_client = chromadb.PersistentClient(path="./chroma_db")
collection = chroma_client.get_or_create_collection(name="nexora_documents")


# Request Modelleri (POST Body için Pydantic Kullanımı)
class QueryRequest(BaseModel):
    query_text: str
    n_results: int = 3


class ChatRequest(BaseModel):
    question: str
    model_name: str = "llama3"


# Yardımcı Fonksiyonlar
def chunk_text(text: str, chunk_size: int = 500, overlap: int = 50) -> List[str]:
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start += chunk_size - overlap
    return chunks


def extract_text_from_file(file_path: str, file_ext: str) -> str:
    extracted_text = ""
    if file_ext == ".pdf":
        reader = PdfReader(file_path)
        for page in reader.pages:
            text = page.extract_text()
            if text:
                extracted_text += text + "\n"
    elif file_ext == ".txt":
        with open(file_path, "r", encoding="utf-8") as f:
            extracted_text = f.read()
    return extracted_text


# Endpoint'ler
@router.post("/upload", summary="Upload, Process and Vectorize Document")
async def upload_document(file: UploadFile = File(...)):
    file_ext = os.path.splitext(file.filename)[1].lower()
    if file_ext not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Desteklenmeyen dosya formatı! İzin verilenler: {', '.join(ALLOWED_EXTENSIONS)}"
        )
    
    file_path = os.path.join(UPLOAD_DIR, file.filename)
    
    try:
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
            
        raw_text = extract_text_from_file(file_path, file_ext)
        text_chunks = chunk_text(raw_text, chunk_size=500, overlap=50)
        
        if text_chunks:
            documents = text_chunks
            metadatas = [{"source": file.filename, "chunk_index": i} for i in range(len(text_chunks))]
            ids = [f"{file.filename}_chunk_{i}" for i in range(len(text_chunks))]
            
            collection.add(
                documents=documents,
                metadatas=metadatas,
                ids=ids
            )
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"İşlem sırasında hata oluştu: {str(e)}"
        )
    finally:
        file.file.close()

    return {
        "filename": file.filename,
        "total_chunks": len(text_chunks),
        "message": "Doküman başarıyla işlendi ve Vektör Veritabanına (ChromaDB) eklendi."
    }


@router.post("/query", summary="Search in Documents")
async def query_documents(request: QueryRequest):
    try:
        results = collection.query(
            query_texts=[request.query_text],
            n_results=request.n_results
        )
        return {
            "query": request.query_text,
            "results": results["documents"][0] if results["documents"] else [],
            "metadatas": results["metadatas"][0] if results["metadatas"] else []
        }
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Arama sırasında hata oluştu: {str(e)}"
        )


@router.post("/chat", summary="Ask Question Based on Uploaded Documents")
async def chat_with_docs(request: ChatRequest):
    try:
        search_results = collection.query(
            query_texts=[request.question],
            n_results=3
        )
        
        retrieved_docs = search_results["documents"][0] if search_results["documents"] else []
        context = "\n\n".join(retrieved_docs)
        
        if not context:
            context = "İlgili herhangi bir doküman içeriği bulunamadı."

        prompt = f"""Aşağıdaki belgelere dayanarak kullanıcının sorusunu Türkçe olarak detaylıca yanıtla. 
Eğer yanıt verilen belgelerde yoksa, kendi genel bilginle yanıtla ama bunu yanıtında belirt.

--- BELGELERDEN GELEN BİLGİ (CONTEXT) ---
{context}

--- KULLANICI SORUSU ---
{request.question}
"""

        response = ollama.chat(
            model=request.model_name,
            messages=[{'role': 'user', 'content': prompt}]
        )

        return {
            "question": request.question,
            "answer": response['message']['content'],
            "retrieved_context_chunks": len(retrieved_docs)
        }

    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"LLM yanıt üretirken hata oluştu: {str(e)}"
        )


@app.get("/", tags=["default"])
async def root():
    return {"message": "Nexora Desktop AI Service Running"}


@app.get("/health", tags=["default"])
async def health_check():
    return {"status": "healthy"}


app.include_router(router)