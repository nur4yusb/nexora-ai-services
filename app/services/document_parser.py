# app/services/document_parser.py
from typing import List
from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document
import os

class DocumentParserService:
    def __init__(self, chunk_size: int = 1000, chunk_overlap: int = 200):
        # RecursiveTextSplitter metinleri mantıksal paragraflardan/cümlelerden böler
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
            length_function=len,
            separators=["\n\n", "\n", " ", ""]
        )

    def load_and_split(self, file_path: str) -> List[Document]:
        """
        Verilen dosya yolundaki (PDF veya TXT) metni okur ve parçalara ayırır.
        """
        ext = os.path.splitext(file_path)[-1].lower()
        
        if ext == ".pdf":
            loader = PyPDFLoader(file_path)
        elif ext in [".txt", ".md"]:
            loader = TextLoader(file_path, encoding="utf-8")
        else:
            raise ValueError(f"Desteklenmeyen dosya formatı: {ext}")

        documents = loader.load()
        chunks = self.text_splitter.split_documents(documents)
        return chunks