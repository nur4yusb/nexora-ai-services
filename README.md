<div align="center">

<img src="assets/nexora-logo.png" alt="Nexora Desktop Logo" width="280"/>

# 🌸 Nexora Desktop

### Local-First • Privacy-Focused • AI-Powered Desktop Assistant

**Nexora Desktop**, yerel yapay zeka modelleri ve RAG mimarisi kullanarak
PDF dokümanları üzerinde anlamsal arama ve soru-cevap işlemleri gerçekleştiren
gizlilik odaklı bir yapay zeka asistanıdır.

Verileriniz bilgisayarınızdan ayrılmaz. 🔐

<br>

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-API-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Ollama](https://img.shields.io/badge/Ollama-Local_AI-black?style=for-the-badge)
![ChromaDB](https://img.shields.io/badge/ChromaDB-Vector_DB-7C3AED?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-purple?style=for-the-badge)

</div>

---

## ✨ Nexora Desktop Nedir?

**Nexora Desktop**, kullanıcıların kendi bilgisayarlarında çalışan yapay zeka
modelleriyle etkileşim kurmasını sağlayan bir AI masaüstü projesidir.

Sistem, yüklenen PDF dokümanlarını analiz eder, metinleri küçük parçalara
ayırır ve bu parçaları **ChromaDB** içerisinde vektör olarak saklar.

Kullanıcı bir soru sorduğunda Nexora:

1. Soruyu analiz eder.
2. ChromaDB üzerinde anlamsal arama gerçekleştirir.
3. Soruyla en alakalı doküman parçalarını bulur.
4. Bu parçaları bağlam (`context`) olarak LLM'e gönderir.
5. Ollama üzerinden çalışan yerel yapay zeka modeliyle yanıt üretir.

Bu yaklaşım **RAG (Retrieval-Augmented Generation)** mimarisine dayanır.

---

# 🚀 Özellikler

- 🤖 Yerel yapay zeka modeli desteği
- 📄 PDF dokümanlarını analiz etme
- 🧠 RAG tabanlı soru-cevap sistemi
- 🔎 Semantic Search (Anlamsal Arama)
- 🗃️ ChromaDB tabanlı vektör veritabanı
- ⚡ FastAPI tabanlı hızlı backend
- 🧩 Chunking & Overlap sistemi
- 🔐 Local-First mimari
- 🌐 İnternet bağlantısına minimum bağımlılık
- 🛡️ Gizlilik odaklı çalışma
- 💾 Kalıcı vektör veritabanı desteği
- 🌸 Nexora'ya özel Sakura temalı tasarım

---

# 🛠️ Kullanılan Teknolojiler

## ⚡ Backend Framework & Sunucu

### FastAPI

Nexora'nın backend API altyapısını oluşturmak için kullanılmaktadır.

FastAPI sayesinde hızlı, modern ve asenkron API endpointleri
oluşturulabilir.

### Uvicorn

FastAPI uygulamasını çalıştırmak için kullanılan **ASGI sunucusudur**.

Backend servisinin yerel bilgisayarda çalışmasını sağlar.

### Pydantic

API üzerinden gelen verilerin doğrulanması ve tip kontrolünün yapılması
için kullanılmaktadır.

Örneğin:

- `QueryRequest`
- `ChatRequest`

gibi veri modellerinin oluşturulmasında kullanılabilir.

---

## 🧠 Yapay Zeka & Vektör Veritabanı

### Ollama

Nexora'nın yerel yapay zeka modelleriyle iletişim kurmasını sağlar.

Örneğin aşağıdaki modeller kullanılabilir:

- Llama 3
- Mistral
- Gemma
- Qwen
- Phi

Ollama sayesinde LLM modelleri kullanıcının kendi bilgisayarında
çalıştırılabilir.

### ChromaDB

Yüklenen dokümanlardan oluşturulan metin parçalarının (`chunks`)
vektör olarak saklanmasını sağlar.

Nexora içerisinde `PersistentClient` kullanılarak veriler kalıcı
olarak yerel bilgisayarda tutulabilir.

ChromaDB ayrıca kullanıcının sorusuna en yakın doküman parçalarının
bulunmasını sağlayan **Semantic Search** işlemlerinde kullanılır.

---

## 📄 Veri İşleme & Dosya Okuma

### PyPDF

PDF dosyalarındaki metinlerin okunması ve ayrıştırılması için
`PdfReader` kullanılmaktadır.

PDF içerisindeki metinler çıkarıldıktan sonra RAG sistemine uygun
şekilde parçalara ayrılır.

### Python Standart Kütüphaneleri

Projede ayrıca çeşitli Python standart kütüphaneleri kullanılmaktadır.

| Kütüphane | Kullanım |
|---|---|
| `os` | Dosya ve klasör işlemleri |
| `shutil` | Dosya taşıma ve kopyalama |
| `typing` | Tip tanımlamaları |
| `pathlib` | Dosya yollarının yönetimi |

---

# 🏗️ Sistem Mimarisi

Nexora aşağıdaki temel veri akışını kullanır:

```text
                    NEXORA DESKTOP
                          │
                          ▼
                   Kullanıcı Sorusu
                          │
                          ▼
                      FastAPI
                          │
                          ▼
                     ChromaDB
                          │
                 Semantic Search
                          │
                          ▼
              İlgili Doküman Parçaları
                          │
                          ▼
                 Context Oluşturma
                          │
                          ▼
                       Ollama
                          │
                          ▼
                  Local LLM Model
                          │
                          ▼
                   AI Yanıtı
🧠 RAG Mimarisi

Nexora'nın temelinde Retrieval-Augmented Generation (RAG)
mimarisi bulunmaktadır.

Normal bir LLM yalnızca eğitim sırasında öğrendiği bilgiler üzerinden
cevap üretirken Nexora, kullanıcının kendi dokümanlarını da bilgi
kaynağı olarak kullanabilir.

Akış temel olarak şöyledir:

PDF
 │
 ▼
PyPDF
 │
 ▼
Metin Çıkarma
 │
 ▼
Chunking
 │
 ▼
Embedding / Vector
 │
 ▼
ChromaDB
 │
 ▼
Semantic Search
 │
 ▼
Relevant Context
 │
 ▼
Ollama + LLM
 │
 ▼
Nexora Response

🧩 Chunking & Overlap

Uzun dokümanlar doğrudan modele gönderilmek yerine küçük metin
parçalarına ayrılır.

Nexora'nın mevcut yaklaşımında:

CHUNK_SIZE = 500
CHUNK_OVERLAP = 50

🔎 Semantic Search

Nexora klasik kelime araması yerine anlamsal arama yaklaşımını
kullanır.

Örneğin dokümanda:

"Yapay zeka modelleri büyük miktarda veri üzerinde eğitilir."

yazarken kullanıcı:

"AI nasıl öğreniyor?"

diye sorabilir.

Cümleler birebir aynı olmasa bile vektör benzerliği sayesinde Nexora
anlamsal olarak ilgili bölümü bulabilir

🔐 Local-First & Privacy-Focused

Nexora'nın temel tasarım hedeflerinden biri kullanıcı gizliliğidir.

Dokümanların ve yapay zeka işlemlerinin mümkün olduğunca kullanıcının
kendi bilgisayarında gerçekleştirilmesi hedeflenmektedir.

Ollama ve ChromaDB'nin yerel çalışması sayesinde hassas dokümanların
harici AI servislerine gönderilmesine gerek kalmadan bir AI sistemi
oluşturulabilir.

📂 Örnek Proje Yapısı
Nexora-Desktop/
│
├── assets/
│   └── nexora-logo.png
│
├── uploads/
│
├── chroma_db/
│
├── app/
│   ├── main.py
│   ├── models.py
│   ├── rag.py
│   └── utils.py
│
├── requirements.txt
├── .gitignore
└── README.md

⚙️ Kurulum

Projeyi bilgisayarınıza klonlayın:
git clone https://github.com/KULLANICI_ADIN/Nexora-Desktop.git
cd Nexora-Desktop

Sanal ortam oluşturun:
python -m venv venv

Windows:

venv\Scripts\activate

Linux / macOS:

source venv/bin/activate

Bağımlılıkları yükleyin:

pip install -r requirements.txt
🦙 Ollama Kurulumu

Nexora'nın yerel LLM kullanabilmesi için bilgisayarınızda
Ollama kurulu olmalıdır.

Örneğin Llama modelini indirmek için:

ollama pull llama3

Modeli test etmek için:

ollama run llama3
▶️ Nexora'yı Çalıştırma

Backend sunucusunu başlatmak için:

uvicorn app.main:app --reload

Varsayılan olarak API:

http://127.0.0.1:8000

adresinde çalışacaktır.

FastAPI Swagger arayüzü:

http://127.0.0.1:8000/docs
📦 Temel Bağımlılıklar
fastapi
uvicorn
pydantic
chromadb
ollama
pypdf
python-multipart

Kurulum:

pip install fastapi uvicorn pydantic chromadb ollama pypdf python-multipart
🗺️ Roadmap

Nexora için planlanan bazı geliştirmeler:

 FastAPI backend
 PDF yükleme sistemi
 PDF metin çıkarma
 Chunking sistemi
 ChromaDB entegrasyonu
 Semantic Search
 Ollama entegrasyonu
 RAG sistemi
 Sohbet geçmişi
 Çoklu doküman yönetimi
 Model seçme sistemi
 Kullanıcı ayarları
 Dark / Light tema
 Kaynak gösterme sistemi
 DOCX / TXT desteği
 Streaming AI responses
 Masaüstü arayüzünün geliştirilmesi
🌸 Nexora Vizyonu

Nexora'nın amacı yalnızca bir chatbot oluşturmak değil;

kişisel, yerel, gizlilik odaklı ve genişletilebilir bir yapay zeka
masaüstü ekosistemi geliştirmektir.

Gelecekte Nexora'nın farklı yerel AI modellerini çalıştırabilen,
dokümanları analiz edebilen ve kullanıcıya günlük bilgisayar
işlemlerinde yardımcı olabilen kapsamlı bir masaüstü asistanına
dönüşmesi hedeflenmektedir.
