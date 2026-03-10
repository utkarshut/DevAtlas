# DevAtlas — Internal Engineering Knowledge Assistant

DevAtlas is an internal engineering assistant built using a **Retrieval-Augmented Generation (RAG)** architecture.
It indexes source code and documentation across multiple repositories and allows engineers to ask natural language questions about the system.

The assistant retrieves relevant code snippets and documentation from a vector database and uses an LLM to generate grounded answers.

---

## ✨ Features

* Automatically syncs multiple Git repositories
* Indexes code and documentation
* Stores embeddings in **Qdrant vector database**
* Semantic search across repositories
* LLM-based grounded answers
* Designed to help new engineers understand the system faster

Example questions:

* Where is change detection implemented?
* Which components use `ChangeDetectionStrategy.OnPush`?
* How is the event bus implemented?
* Which service handles user management?

---

## 🧠 Architecture

The system follows a typical **RAG pipeline**:

Git Repositories
↓
Repository Sync (GitPython)
↓
File Loading & Filtering
↓
Code Chunking
↓
Embedding Model (bge-small-en)
↓
Vector Database (Qdrant)
↓
Semantic Retrieval
↓
LLM (GPT-4o-mini)
↓
Grounded Engineering Answer

---

## 📁 Project Structure

```
devatlas/
│
├── app/                     # Core application logic
│   ├── config.py
│   ├── vector_store.py
│   ├── repo_manager.py
│   ├── ingestion.py
│   └── assistant.py
│
├── scripts/                 # CLI entry points
│   ├── reset_db.py
│   ├── ingest.py
│   └── ask.py
│
├── repos/                   # Cloned repositories
├── docs/                    # Local documentation
│
├── .env
├── requirements.txt
└── README.md
```

---

## ⚙️ Prerequisites

* Python **3.10+**
* Docker
* Git
* OpenAI API key
* Qdrant running locally

---

## 🚀 Setup

### 1. Clone the project

```
git clone <your-project-url>
cd devatlas
```

---

### 2. Create virtual environment

```
python -m venv .venv
source .venv/bin/activate
```

---

### 3. Install dependencies

```
pip install -r requirements.txt
```

---

### 4. Start Qdrant

Run Qdrant using Docker:

```
docker run -p 6333:6333 qdrant/qdrant
```

---

### 5. Configure environment variables

Create `.env` file:

```
OPENAI_API_KEY=your_api_key_here

REPO_BASE_DIR=repos

REPOS=https://github.com/your-org/repo1.git,https://github.com/your-org/repo2.git
```

---

## 📚 Index Repositories

Reset the vector database:

```
python -m scripts.reset_db
```

Ingest repositories:

```
python -m scripts.ingest
```

This will:

* Clone or update repositories
* Read source files
* Generate embeddings
* Store them in Qdrant

---

## 💬 Ask Questions

Run the assistant:

```
python -m scripts.ask
```

Example:

```
Ask DevAtlas: Where is change detection implemented?
```

Example output:

```
Change detection is implemented in the following Angular components:

- ChildAComponent
- ChildBComponent
- ChildCComponent
- ChildDComponent

These components use ChangeDetectionStrategy.OnPush.

Sources:
repos/AngularChangeDetectionLab/src/app/child-a/child-a.component.ts
repos/AngularChangeDetectionLab/src/app/child-b/child-b.component.ts
```

---

## 🔎 Supported File Types

The ingestion pipeline indexes:

* `.ts`
* `.tsx`
* `.js`
* `.jsx`
* `.py`
* `.java`
* `.go`
* `.cs`
* `.md`

Ignored directories:

```
node_modules
.git
dist
build
coverage
.next
```

---

## ⚡ Performance Notes

* Embedding model: `BAAI/bge-small-en`
* Vector dimension: **384**
* Vector distance metric: **cosine similarity**

Batch embeddings are recommended for larger repositories.
# DevAtlas
