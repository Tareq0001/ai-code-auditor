import ast
import os

def analyze_code(path):
    results = []
    if os.path.isfile(path):
        results.extend(_analyze_file(path))
    elif os.path.isdir(path):
        for root, _, files in os.walk(path):
            for file in files:
                if file.endswith('.py'):
                    results.extend(_analyze_file(os.path.join(root, file)))
    return results

def _analyze_file(filepath):
    results = []
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        tree = ast.parse(content)
        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef):
                if not ast.get_docstring(node):
                    results.append({"file": filepath, "line": node.lineno, "issue": f"Missing docstring in function '{node.name}'"})
    except Exception as e:
        results.append({"file": filepath, "line": 0, "issue": f"Error parsing file: {e}"})
    
    # Dummy AI API Integration
    results.append({"file": filepath, "line": 0, "issue": "AI Suggestion: Consider modularizing this file further."})
    return results
