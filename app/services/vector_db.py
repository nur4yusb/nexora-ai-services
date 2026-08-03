# app/services/vector_db.py
from typing import List
from qdrant_client import QdrantClient
from langchain_qdrant import QdrantVectorStore
from langchain_openai import OpenAIEmbeddings
from langchain_core.documents import Document
from app.core.config import settings

class VectorDBService:
    def __init__(self):
        # Qdrant İstemcisi
        self.client = QdrantClient(
            host=settings.QDRANT_HOST,
            port=settings.QDRANT_PORT
        )
        
        # OpenAI Embedding modeli
        self.embeddings = OpenAIEmbeddings(
            openai_api_key=settings.OPENAI_API_KEY,
            model="text-embedding-3-small"
        )
        
        # LangChain Qdrant Entegrasyonu
        self.vector_store = QdrantVectorStore(
            client=self.client,
            collection_name=settings.QDRANT_COLLECTION_NAME,
            embedding=self.embeddings
        )

    def add_documents(self, documents: List[Document]):
        """
        Parçalanmış dokümanları vektörleştirip Qdrant'a kaydeder.
        """
        return self.vector_store.add_documents(documents)

    def search_similar(self, query: str, k: int = 4) -> List[Document]:
        """
        Kullanıcı sorgusuna en yakın metin parçalarını (context) getirir.
        """
        return self.vector_store.similarity_search(query, k=k)