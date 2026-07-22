import argparse
from rich.console import Console
from .analyzer.ast_analyzer import analyze_code
from .reporters.console_reporter import report_results

console = Console()

def main():
    parser = argparse.ArgumentParser(description="AI Code Auditor CLI")
    parser.add_argument("path", help="Path to file or directory to audit")
    args = parser.parse_args()

    console.print(f"[bold green]Auditing path:[/] {args.path}")
    results = analyze_code(args.path)
    report_results(results)

if __name__ == "__main__":
    main()
