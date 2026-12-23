# How to give an AI coding assistant the right files and context

> Companion code for [How to give an AI coding assistant the right files and context](https://analyticsmadesimple.com/tutorials/context-packing-repos-files-and-memory/) on Analytics Made Simple.

## Files

- [`example.py`](./example.py)

## How to run

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

## Building a skeleton generator in plain Python

Here is a small Python example that pulls a lightweight outline of a file's classes and functions, using Python's own built-in syntax parser:

```python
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
```

Feed that skeleton into the context window, and the model immediately sees the module's whole public shape: what classes exist, what methods each one exposes, and what arguments they take. It never spends twenty thousand tokens on internal details it does not need yet. If one specific method actually needs to change, the model can call a targeted read tool for just that line range.

---

Full explanation: [How to give an AI coding assistant the right files and context](https://analyticsmadesimple.com/tutorials/context-packing-repos-files-and-memory/)
