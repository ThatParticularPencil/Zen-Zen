from typing import List

from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.text import Text

from zen.models import GapReport, PipelineResult


def _color_for_urgency(urgency: str) -> str:
    if urgency == "high":
        return "bold red"
    if urgency == "medium":
        return "yellow"
    return "green"


def render_dashboard(results: List[PipelineResult], gap_report: GapReport) -> None:
    console = Console()
    table = Table(title="Zen Ticket Intelligence Dashboard", show_lines=True)
    table.add_column("Ticket ID", style="cyan", no_wrap=True)
    table.add_column("Vertical", style="magenta")
    table.add_column("Category", style="white")
    table.add_column("Urgency", style="bold")
    table.add_column("Sentiment", style="blue")
    table.add_column("Assigned Queue", style="green")
    table.add_column("SLA", style="bright_white")

    for result in results:
        urgency_style = _color_for_urgency(result.classification.urgency)
        table.add_row(
            result.ticket.ticket_id,
            result.classification.vertical,
            result.classification.category,
            f"[{urgency_style}]{result.classification.urgency}[/{urgency_style}]",
            result.classification.sentiment,
            result.routing.queue,
            result.routing.sla,
        )

    console.print(table)

    for result in results:
        body = Text(result.response.reply)
        body.append("\n\n", style="")
        body.append(f"Team: {result.response.team}  |  SLA: {result.response.sla}", style="dim")
        panel = Panel(
            body,
            title=f"{result.ticket.ticket_id} • {result.ticket.vertical}",
            subtitle=result.classification.summary,
            expand=False,
        )
        console.print(panel)

    gap_text = Text("KB Gap Report\n", style="bold underline")
    gap_text.append("Missing categories: ")
    gap_text.append(", ".join(gap_report.missing_categories), style="bold red")
    gap_text.append("\n\nSuggested articles:\n")
    for article in gap_report.suggested_articles:
        gap_text.append(f"• {article.title}: {article.description}\n", style="white")

    console.print(Panel(gap_text, title="Knowledge Base Gap Finder", expand=False))
