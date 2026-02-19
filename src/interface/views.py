from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.padding import Padding
from rich.rule import Rule
from src.domain.models import AggregationResult

def render_summary(story: str, aggregation: AggregationResult, console: Console = None):
    """
    Renders a high-contrast, monochromatic financial summary report.
    """
    if console is None:
        console = Console()

    # 1. Header
    console.print(Padding(Rule("FINANCIAL STORY", style="bold"), (1, 0, 1, 0)))

    # 2. Narrative Story Panel
    story_panel = Panel(
        story,
        title="[bold]Your Insight[/bold]",
        title_align="left",
        padding=(1, 2),
        border_style="bold"
    )
    console.print(story_panel)

    # 3. Category Breakdown Table
    table = Table(
        title="[bold]Category Breakdown[/bold]",
        title_justify="left",
        show_header=True,
        header_style="bold underline",
        box=None, 
        padding=(0, 2),
        caption="[italic]*Note: Categories are non-exclusive; some expenses may appear in multiple tags.[/italic]",
        caption_justify="left"
    )

    table.add_column("Tag")
    table.add_column("Amount", justify="right")
    table.add_column("Time-Trade", justify="right")

    for cat in aggregation.categories:
        table.add_row(
            cat.tag,
            f"${cat.total_amount:.2f}",
            f"{cat.time_trade_hours}h"
        )

    # Add Net Spend Row (The actual money that left the wallet)
    table.add_section()
    table.add_row(
        "[bold]NET LEDGER SPEND[/bold]",
        f"[bold]${aggregation.grand_total:.2f}[/bold]",
        ""
    )

    console.print(Padding(table, (1, 0, 1, 0)))
    console.print(Padding(Rule(style="bold"), (0, 0, 1, 0)))
