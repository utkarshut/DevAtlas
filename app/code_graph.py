import re
import networkx as nx

graph = nx.DiGraph()

def extract_dependencies(content, file_path):

    # imports
    imports = re.findall(r'import\s+.*?from\s+[\'"](.*?)[\'"]', content)

    for imp in imports:
        graph.add_edge(file_path, imp, type="import")

    # Angular dependency injection
    injections = re.findall(r'constructor\((.*?)\)', content)

    for inj in injections:
        services = re.findall(r'(\w+)\s*:', inj)

        for s in services:
            graph.add_edge(file_path, s, type="inject")

def build_graph(documents):

    for doc in documents:

        content = doc["content"]
        path = doc["path"]

        extract_dependencies(content, path)

def find_usage(symbol):

    results = []

    for u, v, data in graph.edges(data=True):

        if symbol.lower() in str(v).lower():
            results.append(u)

    return results