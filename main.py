import os
import typer
from dotenv import load_dotenv
from src.infrastructure.repository import ExpenseRepository
from src.interface.cli import InteractiveShell

# Load environment variables from .env file
load_dotenv()

app = typer.Typer()

@app.command()
def start(db_path: str = "data/ledger.json"):
    """
    Launch the interactive expense logging ritual.
    """
    # Ensure data directory exists
    os.makedirs(os.path.dirname(db_path), exist_ok=True)
    
    # Load config from environment
    try:
        hourly_rate = float(os.getenv("HOURLY_RATE", "0.0"))
    except ValueError:
        hourly_rate = 0.0
        
    user_name = os.getenv("USER_NAME", "User")
    
    repository = ExpenseRepository(db_path)
    shell = InteractiveShell(repository, hourly_rate=hourly_rate, user_name=user_name)
    shell.run()

if __name__ == "__main__":
    app()
