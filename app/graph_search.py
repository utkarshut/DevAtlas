from app.code_graph import find_usage

def search_symbol(symbol):

    usages = find_usage(symbol)

    return [{
        "page_content": f"{symbol} used in {u}",
        "metadata": {"source": u}
    } for u in usages]