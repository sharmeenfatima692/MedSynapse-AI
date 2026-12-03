# MedSynapse AI
### An Intelligent, Document-Grounded Medical Knowledge Assistant Powered by Retrieval-Augmented Generation

MedSynapse AI is an AI-driven medical information assistant designed to retrieve, interpret, and communicate knowledge from structured medical documents. Built on a Retrieval-Augmented Generation (RAG) architecture, the system combines semantic search, vector-based information retrieval, and Large Language Model (LLM) capabilities to generate context-aware responses grounded in the available medical literature.

By integrating Google's Gemini API with ChromaDB and Sentence Transformers, MedSynapse AI establishes a document-centric question-answering workflow that prioritizes contextual relevance, source traceability, and responsible AI-assisted information delivery.

---

## 1. Project Overview

Traditional conversational AI systems may generate responses without direct access to a user's reference documents. MedSynapse AI addresses this limitation through a retrieval-first architecture that identifies relevant information from an indexed medical knowledge base before generating a response.

The application enables users to interact with medical documents through a conversational interface, receive document-grounded explanations, and inspect the associated source references.

**Primary Objective:** To demonstrate the practical application of Retrieval-Augmented Generation, semantic information retrieval, and generative AI within a healthcare-information context.

## 2. Core Capabilities

- **Retrieval-Augmented Question Answering:** Retrieves relevant document segments and incorporates them into the generation context.
- **Semantic Information Retrieval:** Uses dense vector embeddings to identify contextually relevant passages.
- **Document Ingestion and Processing:** Extracts PDF content and transforms it into manageable text segments.
- **Persistent Vector Storage:** Maintains document embeddings and associated metadata through ChromaDB.
- **Context-Constrained Generation:** Instructs the language model to formulate responses using the retrieved medical context.
- **Source Attribution:** Associates generated responses with document names and page-level references.
- **Out-of-Scope Query Handling:** Restricts responses when relevant supporting information is unavailable.
- **Emergency Keyword Detection:** Implements a basic rule-based mechanism to identify selected emergency-related phrases.
- **Interactive Conversational Interface:** Provides a Streamlit-based environment for natural-language interaction.

## 3. Technology Stack

| Technology | Implementation |
|---|---|
| Python | Application development and processing |
| Streamlit | Interactive user interface |
| Google Gemini API | LLM-based response generation |
| Qdrant Cloud | Cloud vector database for live application retrieval|
| ChromaDB | Persistent vector database |
| Sentence Transformers | Semantic embedding generation |
| all-MiniLM-L6-v2 | Text embedding model |
| PyPDF | PDF text extraction |
| Git & GitHub | Version control and project hosting |

## 4. System Architecture and Workflow

MedSynapse AI implements a modular RAG pipeline consisting of document preprocessing, vector indexing, semantic retrieval, and context-grounded response generation.

### End-to-End Processing Pipeline

1. **Document Ingestion:** Medical PDF documents are loaded and their textual content is extracted.
2. **Text Preprocessing:** Extracted content is segmented into smaller, overlapping chunks to preserve contextual continuity.
3. **Embedding Generation:** Sentence Transformers converts each text segment into a numerical vector representation.
4. **Vector Indexing:** Generated embeddings and document metadata are stored in ChromaDB.
5. **Query Processing:** User queries are transformed into embeddings within the retrieval pipeline.
6. **Semantic Retrieval:** ChromaDB identifies relevant document segments based on vector similarity.
7. **Context Assembly:** Retrieved passages are assembled into a structured context for the language model.
8. **Response Generation:** Gemini generates a natural-language response constrained by the retrieved context.
9. **Source Attribution:** Available document and page references are appended to the generated response.

## 5. Repository Structure

```text
MedSynapse-AI/
│
├── app/
│   ├── agents/
│   │   └── answer_generator.py
│   │
│   ├── api/
│   │   └── chat.py
│   │
│   ├── rag/
│   │   ├── document_loader.py
│   │   ├── text_splitter.py
│   │   ├── build_vector_db.py
│   │   └── vector_store.py
│   │
│   ├── config.py
│   └── ...
│
├── data/
│   ├── medical_docs/
│   └── processed/
│
├── app.py
├── requirements.txt
├── .env.example
└── .gitignore
```

## 6. Installation and Configuration

### Prerequisites

- Python 3.10 or later
- Git
- Google Gemini API key
- Required Python dependencies

### Step 1 — Clone the Repository

```bash
git clone https://github.com/sharmeenfatima692/MedSynapse-AI.git
cd MedSynapse-AI
```

### Step 2 — Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### Step 3 — Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4 — Configure Environment Variables

Create a `.env` file in the root directory:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Keep API credentials confidential. Never commit the actual `.env` file to version control.

### Step 5 — Add Medical Documents

Place the permitted PDF documents in:

```text
data/medical_docs/
```

### Step 6 — Generate the Vector Database

```bash
python -m app.rag.build_vector_db
```

### Step 7 — Launch the Application

```bash
python -m streamlit run app.py
```

Access the application through the local URL provided by Streamlit.

## 7. Illustrative Use Cases

The application supports document-grounded questions such as:

- What are the primary physiological functions of the human heart?
- Describe the structural organization of the four cardiac chambers.
- Explain the functional role of the kidneys.
- Retrieve relevant information about human anatomy from the indexed medical literature.

The availability and accuracy of responses depend on the coverage and quality of the indexed documents and the retrieval process.

## 8. Responsible AI and Limitations

MedSynapse AI is an educational prototype for medical-information retrieval and AI-assisted document exploration. It is not a clinically validated decision-support system.

The application does not provide medical diagnoses, prescribe treatments, or replace professional clinical judgement. Its emergency detection mechanism relies on a limited set of predefined keywords and must not be considered a comprehensive emergency-triage solution.

Generated responses and source references should be independently verified against the original documents. Users should consult qualified healthcare professionals for medical decisions. In India, call 112 for emergencies.

## 9. Potential Future Enhancements

- Multi-document ingestion and advanced document management.
- Hybrid retrieval combining semantic and keyword-based search.
- Retrieval evaluation using precision, recall, and ranking metrics.
- Improved citation validation and evidence traceability.
- More comprehensive safety evaluation and emergency handling.
- User authentication and persistent conversational history.
- Cloud deployment, monitoring, and scalable infrastructure.
- Enhanced support for medical tables and structured document content.

## 10. Author

**Sharmeen Fatima**  
MBA — Artificial Intelligence & Data Science

*Areas of Interest: Artificial Intelligence, Machine Learning, Generative AI, Natural Language Processing, and Healthcare Technology.*

---

**MedSynapse AI — Bridging Medical Knowledge and Generative AI Through Context-Aware Retrieval.**
