# app/api/v1/endpoints/documents.py
from fastapi import APIRouter, UploadFile, File, HTTPException, status
from app.services.document_parser import DocumentParserService
from app.services.vector_db import VectorDBService
import os
import shutil

router = APIRouter()

# Geçici yükleme dizini
UPLOAD_DIR = "temp_uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/upload", status_code=status.HTTP_201_CREATED)
async def upload_document(file: UploadFile = File(...)):
    """
    Nexora Desktop üzerinden yüklenen PDF/TXT dosyalarını parçalar ve Qdrant Vektör Veritabanına indeksler.
    """
    # 1. Dosya uzantı kontrolü
    allowed_extensions = [".pdf", ".txt", ".md"]
    file_ext = os.path.splitext(file.filename)[-1].lower()
    
    if file_ext not in allowed_extensions:
        raise HTTPException(
            status_code=400, 
            detail=f"Desteklenmeyen dosya türü. İzin verilenler: {allowed_extensions}"
        )

    temp_file_path = os.path.join(UPLOAD_DIR, file.filename)

    try:
        # 2. Dosyayı geçici klasöre kaydet
        with open(temp_file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        # 3. Dokümanı parçala (Chunking)
        parser = DocumentParserService(chunk_size=1000, chunk_overlap=200)
        chunks = parser.load_and_split(temp_file_path)

        # 4. Vektör Veritabanına (Qdrant) Kaydet
        vector_service = VectorDBService()
        vector_service.add_documents(chunks)

        return {
            "status": "success",
            "filename": file.filename,
            "total_chunks": len(chunks),
            "message": f"{file.filename} başarıyla işlendi ve vektör veritabanına indekslendi."
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Doküman işleme hatası: {str(e)}")

    finally:
        # 5. Temizlik: İşlem bitince geçici dosyayı sil
        if os.path.exists(temp_file_path):
            os.remove(temp_file_path)