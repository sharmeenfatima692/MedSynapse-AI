# MedSynapse AI

### An Intelligent, Document-Grounded Medical Knowledge Assistant Powered by Retrieval-Augmented Generation

MedSynapse AI is an AI-powered medical information assistant designed to retrieve, interpret, and communicate information from medical reference documents. Built using Retrieval-Augmented Generation (RAG), the application combines semantic search, vector databases, and Google's Gemini API to generate context-aware responses grounded in indexed medical literature.

The system uses **ChromaDB for local vector storage and initial document indexing**, while **Qdrant Cloud provides persistent vector storage and retrieval for the deployed application**.

**Live Demo:** https://medsynapse-ai-zoh8cfyyudraeilw6hgcfb.streamlit.app/

**GitHub Repository:** https://github.com/sharmeenfatima692/MedSynapse-AI

---

## 1. Project Overview

Traditional conversational AI systems may generate responses without directly consulting a user's reference documents. MedSynapse AI addresses this limitation through a retrieval-first architecture.

When a user submits a question, the application retrieves relevant passages from its indexed medical knowledge base and supplies them to the Gemini language model. The generated response is grounded in the retrieved context and includes document-level source references.

**Primary Objective:** To demonstrate the practical application of Retrieval-Augmented Generation, semantic information retrieval, vector databases, and generative AI in a healthcare-information context.

## 2. Core Capabilities

- **Retrieval-Augmented Question Answering:** Retrieves relevant medical document segments and uses them to generate context-grounded answers.
- **Semantic Information Retrieval:** Uses dense vector embeddings to identify contextually relevant passages.
- **Document Ingestion and Processing:** Extracts PDF content and divides it into manageable text chunks.
- **Local Vector Storage:** Uses ChromaDB for local vector storage and initial document indexing.
- **Cloud Vector Database:** Uses Qdrant Cloud for persistent vector storage and live application retrieval.
- **Context-Constrained Generation:** Uses the Gemini API to generate responses based on retrieved medical context.
- **Source Attribution:** Provides document names and page-level references with generated responses.
- **Out-of-Scope Query Handling:** Indicates when relevant information is unavailable in the indexed documents.
- **Emergency Keyword Detection:** Identifies selected emergency-related phrases through a rule-based mechanism.
- **Interactive Conversational Interface:** Provides a Streamlit-based interface for natural-language interaction.

## 3. Technology Stack

| Technology | Implementation |
|---|---|
| Python | Application development and processing |
| Streamlit | Interactive user interface |
| Google Gemini API | LLM-based response generation |
| Qdrant Cloud | Cloud vector database for live retrieval |
| ChromaDB | Local vector storage and initial indexing |
| Sentence Transformers | Semantic embedding generation |
| all-MiniLM-L6-v2 | Text embedding model |
| PyPDF | PDF text extraction |
| Git | Version control |
| GitHub | Source-code hosting |
| Streamlit Community Cloud | Application deployment |

## 4. System Architecture and Workflow

MedSynapse AI follows a modular Retrieval-Augmented Generation architecture involving document processing, embedding generation, vector storage, semantic retrieval, and context-grounded answer generation.

### End-to-End Processing Pipeline

1. **Document Ingestion:** Medical PDF documents are loaded and their textual content is extracted.
2. **Text Preprocessing:** Extracted content is divided into smaller, overlapping text chunks.
3. **Embedding Generation:** Sentence Transformers converts each text chunk into a numerical vector representation using all-MiniLM-L6-v2.
4. **Local Vector Indexing:** ChromaDB is used for local vector storage and initial indexing.
5. **Cloud Vector Migration:** Existing indexed vectors are migrated to Qdrant Cloud for persistent cloud-based retrieval.
6. **Query Processing:** User questions are converted into embeddings using the same embedding model.
7. **Semantic Retrieval:** Qdrant Cloud identifies relevant document segments based on vector similarity.
8. **Context Assembly:** Retrieved passages and their metadata are assembled into a structured context.
9. **Response Generation:** Google Gemini generates an answer using the supplied medical context.
10. **Source Attribution:** Document names and page-level references are included with the generated response.

### Architecture Summary

Medical PDF → Text Extraction → Text Chunking → Embeddings → ChromaDB → Qdrant Cloud → Semantic Retrieval → Gemini API → Answer with Sources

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
│   ├── ml/
│   │
│   ├── rag/
│   │   ├── __init__.py
│   │   ├── build_vector_db.py
│   │   ├── document_loader.py
│   │   ├── test_chunking.py
│   │   ├── test_retrieval.py
│   │   ├── text_splitter.py
│   │   └── vector_store.py
│   │
│   ├── tools/
│   │
│   ├── utils/
│   │
│   ├── __init__.py
│   ├── config.py
│   ├── list_models.py
│   ├── test_gemini.py
│   └── test_rag_pipeline.py
│
├── scripts/
│   └── migrate_to_qdrant.py
│
├── app.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

**Note:** Local data, processed vector databases, API credentials, and medical PDF files are excluded from the public repository.

## 6. Installation and Configuration

### Prerequisites

- Python 3.10 or later
- Git
- Google Gemini API key
- Qdrant Cloud account and API credentials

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

Create a `.env` file in the root directory.

Add the following configuration:

```env
GEMINI_API_KEY=your_gemini_api_key
QDRANT_URL=your_qdrant_cluster_url
QDRANT_API_KEY=your_qdrant_api_key
```

Keep API credentials confidential. Never upload the actual `.env` file or API keys to GitHub.

### Step 5 — Configure Medical Documents and Vector Storage

Place the required medical reference documents in the document directory configured by the application.

The document-processing workflow extracts text, creates chunks, and generates embeddings. ChromaDB supports local indexing, while the migration script transfers existing indexed vectors to Qdrant Cloud.

For a fresh setup, ensure the required document-processing and vector migration steps have been completed before running the application.

### Step 6 — Launch the Application

```bash
python -m streamlit run app.py
```

Access the application through the local URL displayed in the terminal.

## 7. Illustrative Use Cases

The application supports document-grounded questions such as:

- What are the primary physiological functions of the human heart?
- What are the four chambers of the human heart?
- Explain the difference between the right atrium and right ventricle.
- What happens after blood leaves the right ventricle?
- Retrieve relevant information about human anatomy from the indexed medical literature.

The application may decline questions that fall outside the coverage of its available medical documents.

## 8. Deployment

MedSynapse AI is deployed using **Streamlit Community Cloud**.

The deployed application connects to:

- **Google Gemini API:** For context-grounded response generation.
- **Qdrant Cloud:** For live vector retrieval.
- **Sentence Transformers:** For semantic embedding generation.

API credentials are configured securely through Streamlit Cloud Secrets rather than being committed to the GitHub repository.

**Live Application:**  
https://medsynapse-ai-zoh8cfyyudraeilw6hgcfb.streamlit.app/

**GitHub Repository:**  
https://github.com/sharmeenfatima692/MedSynapse-AI

## 9. Application Screenshots

The following screenshots demonstrate the application's interface and example responses.

- Application Homepage
- Medical Question and Answer
- Out-of-Scope Query Handling
- Technology Stack

## 10. Responsible AI and Limitations

MedSynapse AI is an educational prototype for medical-information retrieval and AI-assisted document exploration. It is not a clinically validated medical decision-support system.

- The application does not provide medical diagnoses or prescribe treatments.
- Generated responses depend on the quality and coverage of the indexed documents.
- Retrieval results may not always contain all information needed to answer a question.
- Source references should be independently checked against the original documents.
- Emergency keyword detection relies on a limited set of predefined phrases and is not a comprehensive emergency-triage system.
- Users should consult qualified healthcare professionals for medical decisions.
- In India, call **112** in an emergency.

## 11. Potential Future Enhancements

- Multi-document ingestion and advanced document management.
- Hybrid retrieval combining semantic and keyword-based search.
- Retrieval evaluation using precision, recall, and ranking metrics.
- Improved citation validation and evidence traceability.
- More comprehensive safety evaluation and emergency handling.
- User authentication and persistent conversational history.
- Enhanced support for medical tables and structured document content.
- Performance optimization and scalable cloud infrastructure.

## 12. Author

**Sharmeen Fatima**

MBA — Artificial Intelligence & Data Science

**Areas of Interest:** Artificial Intelligence, Machine Learning, Generative AI, Natural Language Processing, and Healthcare Technology.

---

*MedSynapse AI — Bridging Medical Knowledge and Generative AI Through Context-Aware Retrieval.*
