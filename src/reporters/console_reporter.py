from rich.console import Console
from rich.table import Table

console = Console()

def report_results(results):
    if not results:
        console.print("[bold green]No issues found! Your code is pristine.[/]")
        return
    
    table = Table(title="Audit Results")
    table.add_column("File", style="cyan")
    table.add_column("Line", style="magenta")
    table.add_column("Issue", style="red")

    for res in results:
        table.add_row(res["file"], str(res["line"]), res["issue"])
    
    console.print(table)
