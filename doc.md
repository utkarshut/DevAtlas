
# **I Turned Multiple Repos Into One AI Brain for My Codebase**

---

## **Subtitle**

How I built an AI assistant that understands code, documentation, and multiple repositories as one unified system

---

# ## Introduction

I wasn’t working with one codebase.

I was working with many.

Different repositories.
Different services.
Different patterns.

And no single place that explained how everything actually worked together.

---

Whenever I needed to answer something simple like:

> “How is optimization implemented in the system?”

I had to:

* open multiple repositories
* search manually
* read markdown docs
* check commits
* and mentally connect everything

It didn’t feel like engineering.

It felt like assembling a puzzle without the full picture.

---

So I tried using AI tools.

But they failed in a frustrating way.

They either returned:

* random files
* partial answers
* or worse…

```text
Not found in documentation.
```

Even when the answer clearly existed — just in another repository.

---

That’s when I realized something important:

> **AI tools don’t fail because of models.
> They fail because they don’t understand your system as a whole.**

---

So I built something different.

An AI assistant that:

* reads across repositories
* connects code and documentation
* understands implementation patterns
* and treats everything like a **single system**

I call it **DevAtlas**.

And once it started answering correctly…
it completely changed how I interact with code.

**Here’s exactly how I built it.**

---

# ## The Real Problem: Engineering Knowledge Is Fragmented

Modern systems are not single repositories anymore.

They are:

* microservices
* microfrontends
* shared libraries
* distributed teams

Which means knowledge is scattered across:

* Git repositories
* markdown documentation
* commit history
* DevOps tools

---

When developers ask:

```text
Where is this service used?
Why was this implemented?
How does this module work?
```

They are forced to:

* search code
* read docs
* inspect commits
* ask teammates

---

From my earlier version of this idea :

> “Engineering knowledge is distributed, contextual, and highly structured.”

And that’s exactly why traditional search fails.

---

> **The problem is not lack of information.
> It’s lack of connected understanding.**

---

📌 **[Insert Image: Diagram showing multiple repos → fragmented knowledge]**

---

# ## The Idea: One Unified AI Brain for Your System

Instead of treating each repository separately…

I built an AI that sees:

```text
Code + Docs + History → One Knowledge Layer
```

---

Now instead of searching, you can ask:

```text
How is optimization achieved?
Where is ChangeDetectorRef used?
Which component uses this service?
```

And get:

* explanation (from docs)
* implementation (from code)
* reasoning (from patterns)

---

> **Docs explain WHAT.
> Code shows HOW.
> AI connects WHY.**

---

📌 **[Insert Image: Before vs After (manual search vs AI answer)]**

---

# ## Architecture: From Raw Data to Intelligence

The system is built using a multi-stage pipeline:

**DevAtlas RAG Pipeline – End-to-End Flow**

The complete journey from scattered multi-repo data to intelligent, contextual answers happens in this clear sequence:

**Data Sources**  
→ Multiple Git repositories (Angular components, Java services, shared utilities)  
→ Markdown documentation (architecture decisions, optimization guides)  
→ Git commit history & messages

↓

**Ingestion Pipeline**  
→ Filters out noise (node_modules, build folders, binaries)  
→ Parses only relevant files and extensions  
→ Extracts clean, structured content

↓

**Chunking + Enrichment**  
→ Semantic chunking: splits code/docs into meaningful, context-aware pieces  
→ Adds rich metadata to every chunk:  
  • File path & repository name  
  • Language (TypeScript, Java, etc.)  
  • Detected concepts (OnPush, dependency_injection, performance, etc.)  
  • Type (code / documentation)

↓

**Embeddings**  
→ Converts each enriched chunk into dense vectors  
→ Model used: **BAAI/bge-small-en** (fast, high-quality for code & English text)

↓

**Vector Database (Qdrant)**  
→ Stores vectors + full payload (content + metadata)  
→ Enables scalable indexing, metadata filtering, and fast approximate nearest-neighbor search

↓

**Hybrid Search**  
→ Combines:  
  • Semantic vector search (understands meaning & similarity)  
  • Keyword / full-text search (catches exact symbols, function names, file paths)  
→ Greatly reduces “not found” or irrelevant results

↓

**Reranking**  
→ Re-scores initial candidates using a cross-encoder  
→ Model: **ms-marco-MiniLM-L-6-v2**  
→ Removes noise and selects only the highest-relevance context chunks

↓

**Synthesis Layer**  
→ Combines retrieved pieces intelligently:  
  • WHAT → from documentation  
  • HOW → from code implementations  
  • WHY → from detected patterns & concepts  
→ Rewrites everything into coherent, senior-engineer-level explanations

↓

**LLM Answer**  
→ Final polished, human-readable response  
→ Includes explanations, reasoning, code references, file paths, and direct links  
→ Feels like asking a teammate who already knows the entire system

📌 **[Insert Image: Full architecture diagram of DevAtlas]**

---

# ## Step 1: Data Sources

The system indexes multiple sources:

---

### 🔹 Git Repositories

* source code
* architecture
* dependencies

---

### 🔹 Markdown Documentation

* design decisions
* optimization details
* system explanation

---

### 🔹 Git History

From earlier version :

> “Commit messages provide insights into why changes were made.”

This turned out to be extremely valuable.

---

📌 **[Insert Image: Repo + Docs + Git combined view]**

---

# ## Step 2: Smart Ingestion Pipeline

Instead of blindly indexing files, I built a controlled pipeline:

* ignore unnecessary folders (node_modules, build, etc.)
* parse only relevant extensions
* extract meaningful content

---

Then I added something powerful:

👉 **semantic chunking**

Each chunk includes context:

```text
TYPE: code
FILE: child-a.component.ts
LANGUAGE: typescript

CONCEPTS: performance, change_detection

CONTENT:
...
```

---

> This improved accuracy more than changing models.

---

📌 **[Insert Image: Example of enriched chunk with metadata]**

---

# ## Step 3: Embeddings + Vector Database

Each chunk is converted into vectors using:

```text
BAAI/bge-small-en
```

Stored in:

```text
Qdrant
```

---

Metadata example:

```json
{
  "type": "code",
  "language": "typescript",
  "file": "child-a.component.ts"
}
```

---

This allows:

* semantic search
* filtering
* scalable indexing

---

📌 **[Insert Image: Vector DB visualization]**

---

# ## Step 4: Hybrid Search (Major Breakthrough)

Initially:

* vector search missed exact matches
* keyword search missed meaning

---

Solution:

```text
Vector Search + Keyword Search
```

---

Now system can:

* find related concepts
* match exact symbols

---

> This is where the system stopped failing on real queries.

---

📌 **[Insert Image: Hybrid search comparison]**

---

# ## Step 5: Reranking (Accuracy Boost)

After retrieval, results were still noisy.

So I added:

```text
cross-encoder/ms-marco-MiniLM-L-6-v2
```

---

Now:

* irrelevant chunks removed
* best context selected

---

> Reranking transforms retrieval into relevance.

---

📌 **[Insert Image: Before vs after reranking results]**

---

# ## Step 6: Concept Intelligence (No Hardcoding)

Instead of writing rules like:

```python
if "OnPush":
   performance optimization
```

I introduced:

👉 **concept extraction**

Now system detects:

* performance
* dependency injection
* API usage
* state management

---

Across all languages.

---

> This made the system scalable and language-agnostic.

---

📌 **[Insert Image: concept extraction example]**

---

# ## Step 7: Synthesis Layer (The Real Breakthrough)

Earlier problem:

* docs OR code
* never both

---

Now system combines:

```text
Docs → WHAT
Code → HOW
Concepts → WHY
```

---

### Example Answer:

```text
Optimization achieved via:

1. Documentation:
   - shared module usage
   - removal of circular dependencies

2. Code:
   - ChangeDetectionStrategy.OnPush used
   - reduces re-render cycles

3. Pattern:
   - component-level performance optimization
```

---

> This is where DevAtlas started behaving like a real engineer.

---

📌 **[Insert Image: final answer combining docs + code]**

---

# ## What Went Wrong (Real Debugging Lessons)

###  “Not found in documentation”

→ Fixed by indexing docs properly

---

###  Only code OR docs retrieved

→ Fixed by hybrid + synthesis

---

###  Weak answers

→ Fixed with reranker

---

###  Too many hardcoded rules

→ Fixed with concept layer

---

###  Multi-repo confusion

→ Fixed with unified indexing

---

📌 **[Insert Image: debug logs / error screenshots]**

---

# ## Key Lessons

### 1. Retrieval matters more than models

### 2. Hybrid search is essential

### 3. Reranking drastically improves accuracy

### 4. Concepts are better than keywords

### 5. Docs + code together create real understanding

---

📌 **[Insert Image: summary infographic]**

---

# ## Why This Matters (2025–2026 Trends)

This aligns with major shifts:

---

###  AI Developer Assistants

Copilot, Cursor, Cody

---

###  Enterprise RAG Systems

Internal knowledge assistants

---

###  AI-Driven Engineering

Future developers will:

```text
ask instead of search
```

---

📌 **[Insert Image: AI workflow evolution]**

---

# ## Actionable Blueprint

If you want to build this:

1. Index repos + docs
2. Build ingestion pipeline
3. Add embeddings
4. Use vector DB
5. Add hybrid search
6. Add reranker
7. Add concept layer
8. Add synthesis

---

> Do NOT skip retrieval quality.

---

📌 **[Insert Image: step-by-step roadmap]**

---

# ## Conclusion

I didn’t build a search tool.

I built something that feels like:

```text
a senior engineer inside my codebase
```

---

It doesn’t just say:

```text
“Here’s the file”
```

It says:

```text
“Here’s what’s happening, why it matters, and where it’s implemented”
```

---

And the biggest shift?

> **From multiple repositories…
> to one intelligent system.**

---

If this resonated:

👏 clap
💬 share your thoughts
🔁 share with your team


# ## Add Before Publishing

### 🔗 GitHub Repo

[Insert your DevAtlas repo link]

---

### 🎥 Demo Video

[Insert Loom / screen recording]

---

### 🖼 Screenshots

* terminal output
* architecture diagram
* before/after results
* hybrid search logs


# ## Tags

Artificial Intelligence
Software Engineering
Machine Learning
Developer Tools
System Design
RAG
Programming
Startups
