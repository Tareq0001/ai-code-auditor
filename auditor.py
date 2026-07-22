import argparse
import ast

def analyze_code(file_path):
    print(f"Auditing file: {file_path}")
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            code = f.read()
    except FileNotFoundError:
        print("File not found.")
        return

    try:
        tree = ast.parse(code)
    except SyntaxError as e:
        print(f"Syntax error in file: {e}")
        return

    # Mock AI analysis based on simple AST traversal
    issues_found = []
    
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef):
            if len(node.body) > 20:
                issues_found.append(f"Function '{node.name}' at line {node.lineno} is too long. Consider refactoring.")
            if not ast.get_docstring(node):
                issues_found.append(f"Function '{node.name}' at line {node.lineno} is missing a docstring.")
        elif isinstance(node, ast.ExceptHandler):
            if node.type is None:
                issues_found.append(f"Bare 'except' at line {node.lineno} found. This is a security/reliability risk.")

    print("\n--- Audit Report ---")
    if not issues_found:
        print("No obvious issues found! Looks good.")
    else:
        for issue in issues_found:
            print(f"[WARNING] {issue}")
            
    print("\n[AI Suggestion] Consider using type hints for better code maintainability.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="AI Code Auditor CLI")
    parser.add_argument("file", help="Path to the Python file to audit")
    args = parser.parse_args()
    
    analyze_code(args.file)
