# AI Code Auditor CLI

A command-line tool that acts as an intelligent pair programmer, auditing your Python code for maintainability, security, and best practices.

## Concept
This MVP uses Python's built-in `ast` module to analyze code structure (simulating what an AI might look for before making suggestions) and flags potential issues like long functions or missing documentation.

## How to run
```bash
python auditor.py sample_code.py
```
