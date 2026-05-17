"""DocuMind - Multi-agent intelligent documentation generation & maintenance pipeline."""
import asyncio
import json
import sys
from pathlib import Path

import click
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.progress import Progress, SpinnerColumn, TextColumn

from .config import Config
from .agents.scanner import ScannerAgent
from .agents.writer import WriterAgent
from .agents.diagram import DiagramAgent
from .agents.translator import TranslatorAgent
from .agents.auditor import AuditorAgent

console = Console()


class DocuMindPipeline:
    def __init__(self, config: Config):
        self.config = config
        self.scanner = ScannerAgent(config)
        self.writer = WriterAgent(config)
        self.diagram = DiagramAgent(config)
        self.translator = TranslatorAgent(config)
        self.auditor = AuditorAgent(config)

    async def run(self, codebase_path: str, project_context: str = "",
                  language: str = "zh", output: str = "documind_report.json"):
        console.print(Panel("[bold cyan]DocuMind Pipeline[/bold cyan]", title="Documentation Generation & Maintenance"))

        with Progress(SpinnerColumn(), TextColumn("[progress.description]{task.description}")) as progress:
            task = progress.add_task("Initializing...", total=None)

            # Agent 1: Scan
            progress.update(task, description="[cyan]Agent 1/5: Scanning codebase...[/cyan]")
            scan_result = await self.scanner.scan(codebase_path, project_context)
            progress.update(task, description="[green]Agent 1/5: Codebase scanned[/green]")

            # Agent 2: Write
            progress.update(task, description="[cyan]Agent 2/5: Generating documentation...[/cyan]")
            doc_result = await self.writer.generate(scan_result, doc_type="all", language=language)
            progress.update(task, description="[green]Agent 2/5: Documentation generated[/green]")

            # Agent 3: Diagram
            progress.update(task, description="[cyan]Agent 3/5: Creating diagrams...[/cyan]")
            diagram_result = await self.diagram.generate(scan_result, diagram_types="all")
            progress.update(task, description="[green]Agent 3/5: Diagrams created[/green]")

            # Agent 4: Translate
            progress.update(task, description="[cyan]Agent 4/5: Translating documentation...[/cyan]")
            source_lang = "en" if language == "zh" else "zh"
            translate_result = await self.translator.translate(doc_result, source_lang=source_lang, target_lang=language)
            progress.update(task, description="[green]Agent 4/5: Translation complete[/green]")

            # Agent 5: Audit
            progress.update(task, description="[cyan]Agent 5/5: Auditing documentation...[/cyan]")
            audit_result = await self.auditor.audit(doc_result, scan_result)
            progress.update(task, description="[green]Agent 5/5: Audit complete[/green]")

        # Build final output
        final = {
            "pipeline": "DocuMind",
            "scan": scan_result,
            "documentation": doc_result,
            "diagrams": diagram_result,
            "translation": translate_result,
            "audit": audit_result,
        }
        Path(output).write_text(json.dumps(final, indent=2, ensure_ascii=False), encoding="utf-8")

        # Display summary
        table = Table(title="DocuMind Summary")
        table.add_column("Metric", style="cyan")
        table.add_column("Value", style="green")

        if "docs_generated" in doc_result:
            table.add_row("Docs Generated", ", ".join(doc_result["docs_generated"]))
        if "word_count" in doc_result:
            table.add_row("Word Count", str(doc_result["word_count"]))
        if "coverage" in doc_result:
            table.add_row("Coverage", str(doc_result["coverage"]))
        if "diagrams_generated" in diagram_result:
            table.add_row("Diagrams", ", ".join(diagram_result["diagrams_generated"]))
        if "overall_score" in audit_result:
            table.add_row("Audit Score", f"{audit_result['overall_score']}/100")
        if "verdict" in audit_result:
            table.add_row("Verdict", audit_result["verdict"])

        console.print(table)
        console.print(f"\n[bold green]Report saved to {output}[/bold green]")


@click.group()
def cli():
    pass


@cli.command()
@click.argument("codebase_path")
@click.option("--context", "-c", default="", help="Project context description")
@click.option("--language", "-l", default="zh", help="Target language (zh/en)")
@click.option("--output", "-o", default="documind_report.json", help="Output file")
def generate(codebase_path, context, language, output):
    """Generate documentation for a codebase using AI agents."""
    config = Config()
    if not config.api_key:
        console.print("[red]Error: DOCUMIND_API_KEY not set. Copy .env.example to .env and add your key.[/red]")
        sys.exit(1)
    pipeline = DocuMindPipeline(config)
    asyncio.run(pipeline.run(codebase_path, context, language, output))


if __name__ == "__main__":
    cli()
