# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to give an AI coding assistant the right files and context (https://analyticsmadesimple.com/tutorials/context-packing-repos-files-and-memory/)
# License: MIT

import ast

def generate_ast_skeleton(source_code: str) -> str:
    """Extract class and function signatures while stripping implementation bodies."""
    tree = ast.parse(source_code)
    skeleton_lines = []
    
    for node in tree.body:
        if isinstance(node, ast.ClassDef):
            skeleton_lines.append(f"class {node.name}:")
            # Extract docstring if present
            doc = ast.get_docstring(node)
            if doc:
                skeleton_lines.append(f'    """{doc.strip()}"""')
            for item in node.body:
                if isinstance(item, ast.FunctionDef):
                    args = [a.arg for a in item.args.args]
                    skeleton_lines.append(f"    def {item.name}({', '.join(args)}): ...")
        elif isinstance(node, ast.FunctionDef):
            args = [a.arg for a in node.args.args]
            skeleton_lines.append(f"def {node.name}({', '.join(args)}): ...")
            
    return "\n".join(skeleton_lines)

# Example usage:
# A 500-line service file with 12 methods is condensed into 25 lines of clear interface contracts.
