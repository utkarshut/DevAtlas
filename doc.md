# How I Built an AI Assistant to Search Git Repositories Using RAG, Vector Databases, and Hybrid Search
---

# SEO Title Options

**1️⃣** How I Built an AI Assistant to Search Git Repositories Using RAG, Vector Databases, and Hybrid Search

**2️⃣** Building an AI Code Search Engine for Git Repositories with RAG and Vector Databases

**3️⃣** Designing an AI Developer Assistant That Understands Git Repositories and Documentation

---

# Subtitle (SEO Optimized)

Building a developer knowledge assistant using RAG architecture, vector databases, hybrid retrieval, and reranking.

---

# The Hidden Problem Inside Engineering Teams

Most engineering knowledge inside companies is scattered across multiple systems.

Some information lives in Git repositories.

Some lives in markdown documentation.

Some is buried inside DevOps tools like Azure DevOps or Jira.

And sometimes the only place knowledge exists is inside someone’s head.

When engineers need answers to questions like:

```
Where is this service used?
Why was this feature implemented?
Which component depends on this module?
```

the process usually looks like this:

Search the repository.
Search the documentation.
Look through commit history.
Open task tickets.
Ask teammates.

This process is slow and inefficient.

Traditional search tools also struggle because engineering knowledge is **distributed, contextual, and highly structured**.

Keyword search alone is rarely enough.

So I started exploring a question:

**What if AI could understand the entire engineering knowledge base and answer questions instantly?**

---

# The Idea: An AI Assistant for Engineering Knowledge

The idea was to build an AI assistant capable of searching across engineering knowledge sources such as:

* Git repositories
* Markdown documentation
* Git commit history
* DevOps tasks
* Infrastructure documentation

Instead of manually searching multiple systems, developers can ask natural language questions such as:

```
Where is ChangeDetectorRef used?
Which module imports BillingService?
Which commit introduced this feature?
```

The assistant retrieves relevant code, documentation, and context — and generates a meaningful answer.

This architecture is based on **Retrieval Augmented Generation (RAG)**.

However, building a good RAG system requires careful design of the **retrieval layer**.

---

# Architecture of the System

The system is built using a multi-stage pipeline.

```
Data Sources
      ↓
Document Processing
      ↓
Chunking
      ↓
Embeddings
      ↓
Vector Database
      ↓
Hybrid Search
      ↓
Reranking
      ↓
LLM Response
```

---

### 📌 Placeholder: Architecture Diagram

Add a diagram here.

Example:

```
Git Repositories
Markdown Docs
Git History
        │
        ▼
   Ingestion Pipeline
        │
        ▼
   Embedding Model
        │
        ▼
   Vector Database (Qdrant)
        │
        ▼
 Hybrid Retrieval Engine
        │
        ▼
     Reranker
        │
        ▼
       LLM
        │
        ▼
 Developer Answer
```

---

# Data Sources

The system indexes knowledge from multiple sources.

### Git Repositories

Repositories provide:

* source code
* architecture logic
* configuration
* module dependencies

This is the primary source of implementation knowledge.

---

### Markdown Documentation

Engineering teams often maintain documentation in markdown files.

Examples include:

```
README.md
architecture docs
design notes
performance optimization guides
```

These documents provide architectural explanations that code alone cannot.

---

### Git History

Commit messages provide valuable insights into **why changes were made**.

Example commit message:

```
Improve Angular change detection performance
```

This adds historical context to the system.

---

### DevOps Work Items

DevOps systems contain:

* feature descriptions
* bug reports
* technical discussions
* implementation reasoning

This connects **business context to engineering implementation**.

---

# Document Processing

Once the data is collected, the system converts it into structured documents.

Each document is stored with metadata:

```
{
  content: text,
  metadata: {
    source,
    repository,
    language,
    document_type
  }
}
```

Metadata enables filtering during retrieval.

---

# Chunking Strategy

Large files are split into smaller pieces before embedding.

Example configuration:

```
chunk_size = 800
chunk_overlap = 150
```

Chunking improves retrieval accuracy because vector search works best with focused information segments.

---

# Embeddings

Each chunk is converted into a vector representation using an embedding model.

The system uses:

```
BAAI/bge-small-en
```

Embeddings represent semantic meaning.

For example:

```
Angular change detection
ChangeDetectorRef
manual change detection
```

These concepts become closely related in vector space.

---

# Vector Database

The embeddings are stored inside a vector database.

This project uses:

**Qdrant**

Vector databases allow fast similarity search across millions of embeddings.

Benefits include:

* efficient nearest neighbor search
* metadata filtering
* scalable indexing

---

# Hybrid Search

Vector search alone is not enough.

It struggles with:

* exact class names
* API identifiers
* configuration keys

To solve this, the system combines:

```
Vector search
+
Keyword search
```

Vector search finds semantically similar documents.

Keyword search ensures exact symbol matches.

This significantly improves retrieval accuracy.

---

# Reranking

After retrieval, the system may have dozens of candidate results.

A **cross-encoder reranking model** evaluates each result against the query.

Model used:

```
cross-encoder/ms-marco-MiniLM-L-6-v2
```

Cross-encoders analyze the query and document together.

This dramatically improves ranking quality.

---

# LLM Response Generation

Once the most relevant documents are retrieved, they are passed to a language model.

The LLM receives:

```
User Question
+
Retrieved Context
```

The model then generates a final answer.

This approach ensures answers are grounded in actual data rather than hallucinated.

---

# End-to-End Flow

When a developer asks a question like:

```
Where is ChangeDetectorRef used?
```

the system performs the following steps.

```
User Question
      ↓
Query Processing
      ↓
Query Embedding
      ↓
Vector Search
      ↓
Keyword Search
      ↓
Hybrid Retrieval
      ↓
Reranking
      ↓
Context Selection
      ↓
LLM Answer
```

Each stage improves the quality of the final response.

---

# Implementation

To validate the architecture, I built a working prototype.

The system automatically clones repositories and indexes their contents.

Example repository synchronization:

```python
def sync_repositories():
    for repo_url in REPOS:
        Repo.clone_from(repo_url, repo_path)
```

Files are parsed, chunked, embedded, and stored in the vector database.

Embeddings are generated using:

```python
embeddings = HuggingFaceEmbeddings(
    model_name="BAAI/bge-small-en"
)
```

Developers can interact with the assistant using a command-line interface.

Example query:

```
Ask DevAtlas: Where is ChangeDetectorRef used?
```

---

### 📌 Placeholder: Terminal Screenshot

Add a screenshot showing:

```
python -m scripts.ask

Ask DevAtlas: Where is ChangeDetectorRef used?
```

Show retrieved files and output.

---

# Key Concepts Explained

### Retrieval Augmented Generation (RAG)

RAG combines:

```
Knowledge Retrieval
+
Language Model Reasoning
```

Instead of relying only on training data, the model retrieves information from external sources.

---

### Embeddings

Embeddings convert text into vectors representing semantic meaning.

Similar concepts appear close together in vector space.

---

### Vector Databases

Vector databases enable fast similarity search across embeddings.

They are essential for semantic search systems.

---

### Hybrid Search

Hybrid search combines semantic search and keyword search.

This ensures both conceptual and exact matches are retrieved.

---

### Reranking Models

Reranking models evaluate the relevance of retrieved documents.

They significantly improve retrieval accuracy.

---

# Challenges Faced

Building this system revealed several challenges.

### Retrieval Quality

Vector search alone often returns noisy results.

Hybrid search and reranking improve accuracy.

---

### Context Limits

LLMs have limited context windows.

Chunking and reranking help select the most relevant information.

---

### Indexing Pipelines

Keeping repositories and documentation synchronized requires robust ingestion pipelines.

---

# How This Helps Enterprises

Systems like this can power internal engineering assistants.

Potential applications include:

* developer knowledge assistants
* DevOps documentation search
* internal developer platforms
* faster onboarding of engineers

Engineers can ask questions and receive answers instantly instead of navigating multiple systems.

---

# Lessons Learned

Several lessons emerged from building this system.

Retrieval quality matters more than model size.

Hybrid search significantly improves results.

Reranking dramatically increases answer accuracy.

Indexing strategy is critical to system performance.

---

# Future Improvements

There are many directions to extend this system.

Possible improvements include:

* graph-based code dependency retrieval
* better reranking models
* feedback-driven learning
* evaluation pipelines
* real-time indexing of commits and documentation

---

# Conclusion

Engineering knowledge inside organizations is growing rapidly.

But finding the right information is still difficult.

By combining embeddings, vector databases, hybrid search, and reranking, we can build AI systems that understand engineering knowledge across repositories, documentation, and DevOps tools.

The result is a powerful developer assistant that helps engineers navigate complex systems and find answers instantly.

As software systems continue to grow in complexity, tools like this will become an essential part of the engineering toolkit.

---

# 📌 Placeholder: Demo Video

Add a short demo video showing:

1️⃣ indexing repositories
2️⃣ asking a question
3️⃣ system retrieving context and answering

---

# 📌 Placeholder: GitHub Repository

Add your project link:

```
Source code:
https://github.com/<your-repo>
```

---

# Suggested Medium Tags

```
Artificial Intelligence
Software Engineering
Machine Learning
Developer Tools
System Design
```

---

# LinkedIn Post Hook

Most engineering knowledge inside companies is buried inside Git repositories, documentation, and DevOps tools.

I recently built an AI assistant that can search across all of them using:

RAG architecture
vector databases
hybrid search
reranking

The system can answer questions like:

“Where is this service used?”
“Which commit introduced this feature?”

Here’s the architecture and lessons from building it 👇
