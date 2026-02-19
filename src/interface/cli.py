import time
from datetime import datetime, timedelta, date
from prompt_toolkit import PromptSession
from prompt_toolkit.patch_stdout import patch_stdout
from rich.console import Console
from src.domain.parser import parse_input, ParsingError
from src.infrastructure.repository import ExpenseRepository
from src.domain.analyzer import calculate_time_trade, get_missing_dates, get_missing_date_objects, aggregate_by_tag
from src.domain.storyteller import generate_story
from src.interface.views import render_summary

class InteractiveShell:
    """
    The main interactive CLI shell for logging expenses.
    """
    def __init__(self, repository: ExpenseRepository, hourly_rate: float = 0.0, user_name: str = "User"):
        self.repo = repository
        self.hourly_rate = hourly_rate
        self.user_name = user_name
        self.console = Console()
        self._session = None 
        self.last_entries = []
        self.exit_commands = ['exit', 'quit', 'done', 'close']
        self.summary_commands = ['summary', 'report', 'stats']
        self.help_commands = ['help', '?', 'commands']
        self.catch_up_queue = []

    @property
    def session(self):
        if self._session is None:
            self._session = PromptSession()
        return self._session

    def is_duplicate(self, expense) -> bool:
        now = datetime.now()
        self.last_entries = [e for e in self.last_entries if now - e['added_at'] < timedelta(seconds=60)]
        for entry in self.last_entries:
            if (entry['amount'] == expense.amount and 
                entry['description'] == expense.description and 
                entry['tags'] == expense.tags and
                entry['expense_date'] == expense.timestamp.date()):
                return True
        return False

    def display_help(self):
        self.console.print("\n[bold]Available Commands:[/bold]")
        self.console.print("  [amount] [desc] #[tag] - Log a new expense (e.g. '12.50 lunch #food')")
        self.console.print("  yesterday [input]      - Log for a past date")
        self.console.print("  summary                - View your financial story and breakdown")
        self.console.print("  undo                   - Remove the last entry added in this session")
        self.console.print("  help                   - Show this help message")
        self.console.print("  exit / done            - Save and close")
        if self.catch_up_queue:
            self.console.print("  [bold]Catch-up Mode:[/bold]")
            self.console.print("  skip                   - Skip current missing day")
            self.console.print("  skip all               - Exit catch-up mode and return to standard prompt\n")
        else:
            print("")

    def run(self):
        """
        Runs the interactive loop.
        """
        try:
            expenses = self.repo.get_all()
        except Exception as e:
            self.console.print(f"\n🚨 [bold]Ledger Error:[/bold] {e}")
            self.console.print("To fix this, please copy the latest file from 'data/backups/'")
            self.console.print("and rename it to 'ledger.json' in the 'data/' directory.\n")
            return

        # 1. Detailed Gap Analysis
        missing_dates_formatted = get_missing_dates(expenses)
        
        if missing_dates_formatted:
            # Load date objects for logic
            missing_date_objs = get_missing_date_objects(expenses)
            missing_date_objs.sort()
            self.catch_up_queue = missing_date_objs
            
            self.console.print(f"\nWelcome back, [bold]{self.user_name}[/bold]. I see {len(missing_dates_formatted)} missing entries:")
            for d in missing_dates_formatted:
                self.console.print(f"  • {d}")
            self.console.print("\nWant to catch up? (Type 'skip' to move on, 'skip all' to exit catch-up, or 'help')")
        else:
            self.console.print(f"\nWelcome back, [bold]{self.user_name}[/bold]. [bold]System Ready.[/bold]")
            self.console.print("Type '45.00 groceries #home' to start your ritual or 'help' for commands.")

        while True:
            try:
                target_date = None
                prompt_prefix = "> "
                
                if self.catch_up_queue:
                    target_date = self.catch_up_queue[0]
                    prompt_prefix = f"({target_date.strftime('%b %d')}) > "

                with patch_stdout():
                    user_input = self.session.prompt(prompt_prefix).strip()
                
                if not user_input:
                    continue
                
                cmd_lower = user_input.lower()
                
                if cmd_lower in self.exit_commands:
                    self.console.print("Data saved. Exiting.")
                    break
                
                if cmd_lower in self.help_commands:
                    self.display_help()
                    continue

                if cmd_lower in self.summary_commands:
                    current_expenses = self.repo.get_all()
                    aggregation = aggregate_by_tag(current_expenses, self.hourly_rate)
                    story = generate_story(aggregation)
                    render_summary(story, aggregation)
                    continue

                # Catch-up specific commands
                if self.catch_up_queue:
                    if cmd_lower == 'skip':
                        self.catch_up_queue.pop(0)
                        continue
                    if cmd_lower == 'skip all':
                        self.catch_up_queue = []
                        self.console.print("Skipped remaining gaps. Returning to standard mode.")
                        continue

                # Parse and Save
                expense = parse_input(user_input)
                
                if target_date:
                    expense.timestamp = datetime.combine(target_date, datetime.now().time())
                
                if self.is_duplicate(expense):
                    self.console.print("[yellow]Wait, I think you already added that! If not, try again in a minute.[/yellow]")
                    continue
                
                self.repo.save(expense)
                
                self.last_entries.append({
                    'amount': expense.amount,
                    'description': expense.description,
                    'tags': expense.tags,
                    'expense_date': expense.timestamp.date(),
                    'added_at': datetime.now()
                })
                
                tt_hours = calculate_time_trade(expense.amount, self.hourly_rate)
                tt_str = f" (Time-Trade: {tt_hours}h)" if self.hourly_rate > 0 else " (Time-Trade: N/A)"
                
                tag_str = f" to #{expense.tags[0]}" if expense.tags else ""
                date_str = f" for {expense.timestamp.strftime('%A, %b %d')}"
                self.console.print(f"Added ${expense.amount:.2f}{tag_str}{date_str}{tt_str}. [bold]Done.[/bold]")
                
                if self.catch_up_queue:
                    self.catch_up_queue.pop(0)
                    if not self.catch_up_queue:
                        self.console.print("All gaps filled! [bold]System Ready.[/bold]")
                
            except ParsingError as e:
                self.console.print(f"[yellow]{str(e)}[/yellow]")
            except KeyboardInterrupt:
                continue
            except EOFError:
                break
            except Exception as e:
                self.console.print(f"An unexpected error occurred: {e}")
