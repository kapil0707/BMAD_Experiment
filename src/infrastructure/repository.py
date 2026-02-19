from tinydb import TinyDB
from src.domain.models import Expense
from src.infrastructure.atomic_storage import AtomicJSONStorage

class ExpenseRepository:
    """
    Infrastructure adapter for Expense domain models using TinyDB with atomic writes.
    """
    def __init__(self, db_path: str):
        self.db_path = db_path
        # Initialize TinyDB with custom atomic storage
        self.db = TinyDB(db_path, storage=AtomicJSONStorage)

    def save(self, expense: Expense) -> None:
        """
        Save an expense to the local ledger.
        """
        # Convert Pydantic model to dict for TinyDB
        data = expense.model_dump()
        # Convert datetime to ISO string for JSON serialization
        data['timestamp'] = data['timestamp'].isoformat()
        
        self.db.insert(data)

    def get_all(self) -> list[Expense]:
        """
        Retrieve all expenses from the local ledger.
        """
        records = self.db.all()
        expenses = []
        for record in records:
            # Reconstitute into Pydantic model
            expenses.append(Expense.model_validate(record))
        return expenses

    def clear(self) -> None:
        """
        Clear all records from the database.
        """
        self.db.truncate()
