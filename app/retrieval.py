from langchain_community.embeddings import HuggingFaceEmbeddings
from qdrant_client import QdrantClient
from app.keyword_search import KeywordSearch
from app.config import COLLECTION_NAME, QDRANT_HOST, QDRANT_PORT
from app.reranker import rerank
from app.graph_search import search_symbol

embeddings = HuggingFaceEmbeddings(
    model_name="BAAI/bge-small-en"
)

client = QdrantClient(QDRANT_HOST, port=QDRANT_PORT)

keyword_engine = None


def init_keyword_engine():

    global keyword_engine

    points, _ = client.scroll(
        collection_name=COLLECTION_NAME,
        limit=10000,
        with_payload=True
    )

    documents = []

    for p in points:
        documents.append({
            "text": p.payload["page_content"],
            "source": p.payload["metadata"]["source"]
        })

    keyword_engine = KeywordSearch(documents)


def detect_query_type(query):

    q = query.lower()

    code_keywords = [
        "class","service","method","function","component",
        "where","usage","implement","inject","call","reference"
    ]

    if any(x in q for x in code_keywords):
        return "code"

    if any(x in q for x in ["commit","history","change","git"]):
        return "git"

    return "doc"


def detect_language(query):

    q = query.lower()

    if "java" in q:
        return "java"

    if "python" in q:
        return "python"

    if "angular" in q or "component" in q:
        return "typescript"

    return None


def extract_symbol(query):

    words = query.replace("?", "").split()

    for w in words:
        if w[0].isupper():
            return w

    return None


def hybrid_search(query):

    # Graph search first
    if "where is" in query.lower():

        symbol = extract_symbol(query)

        if symbol:
            graph_results = search_symbol(symbol)

            if graph_results:
                return graph_results

    global keyword_engine

    if keyword_engine is None:
        init_keyword_engine()

    query_vector = embeddings.embed_query(query)

    query_type = detect_query_type(query)
    language = detect_language(query)

    if language and not language_exists(language):
        return [{
            "page_content": f"No {language} files found in indexed repositories.",
            "metadata": {"source": "system"}
        }]

    filters = []
    vector_results = []

    # --- Code search ---
    code_filter = {
        "must": [
            {"key": "metadata.type", "match": {"value": "code"}}
        ]
    }

    if language:
        code_filter["must"].append({
            "key": "metadata.language",
            "match": {"value": language}
        })

    code_results = client.search(
        collection_name=COLLECTION_NAME,
        query_vector=query_vector,
        limit=12,
        query_filter=code_filter
    )

    vector_results.extend(code_results)


    # --- Docs search ---
    doc_results = client.search(
        collection_name=COLLECTION_NAME,
        query_vector=query_vector,
        limit=8,
        query_filter={
            "must":[
                {"key":"metadata.type","match":{"value":"doc"}}
            ]
        }
    )

    vector_results.extend(doc_results)


    # --- Git search ---
    git_results = client.search(
        collection_name=COLLECTION_NAME,
        query_vector=query_vector,
        limit=5,
        query_filter={
            "must":[
                {"key":"metadata.type","match":{"value":"git"}}
            ]
        }
    )

    vector_results.extend(git_results)
    keyword_results = keyword_engine.search(query, limit=5)

    combined = []
    seen_sources = set()

    for r in vector_results:

        src = r.payload["metadata"]["source"]

        if src in seen_sources:
            continue

        seen_sources.add(src)
        combined.append(r.payload)

    for r in keyword_results:

        if r["source"] in seen_sources:
            continue

        seen_sources.add(r["source"])

        combined.append({
            "page_content": r["text"],
            "metadata": {"source": r["source"]}
        })

    reranked = rerank(query, combined, top_k=10)

    return reranked


def language_exists(language):

    result = client.scroll(
        collection_name=COLLECTION_NAME,
        limit=1,
        with_payload=True,
        scroll_filter={
            "must":[
                {
                    "key":"metadata.language",
                    "match":{"value":language}
                }
            ]
        }
    )

    points, _ = result
    return len(points) > 0