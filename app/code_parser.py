from tree_sitter_languages import get_parser

PARSERS = {
    ".ts": get_parser("typescript"),
    ".tsx": get_parser("typescript"),
    ".js": get_parser("javascript"),
    ".py": get_parser("python"),
    ".java": get_parser("java"),
}


def extract_code_units(content, file_path):

    ext = "." + file_path.split(".")[-1]

    parser = PARSERS.get(ext)

    if not parser:
        return []

    try:
        tree = parser.parse(bytes(content, "utf8"))
    except:
        return []

    root = tree.root_node

    units = []

    for node in root.children:

        if node.type in [
            "class_definition",
            "class_declaration",
            "function_definition",
            "method_definition"
        ]:

            code = content[node.start_byte:node.end_byte]

            units.append({
                "content": code,
                "file": file_path,
                "type": node.type
            })

    return units

    try:
        tree = parser.parse(bytes(content, "utf8"))
    except:
        return []

    root = tree.root_node

    units = []

    for node in root.children:

        if node.type in [
            "class_declaration",
            "function_declaration",
            "method_definition"
        ]:

            code = content[node.start_byte:node.end_byte]

            units.append({
                "content": code,
                "file": file_path,
                "type": node.type
            })

    return units