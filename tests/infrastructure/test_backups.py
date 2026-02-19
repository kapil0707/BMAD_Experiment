import os
import time
from src.domain.models import Expense
from src.infrastructure.repository import ExpenseRepository

def test_backup_creation(tmp_path):
    # Given
    db_file = tmp_path / "ledger.json"
    backup_dir = tmp_path / "backups"
    repo = ExpenseRepository(str(db_file))
    expense = Expense(amount=10.0, description="Test backup")
    
    # When
    repo.save(expense)
    
    # Then
    assert os.path.exists(str(backup_dir))
    backups = os.listdir(str(backup_dir))
    assert len(backups) == 1
    assert backups[0].startswith("ledger_")

def test_backup_rotation(tmp_path):
    # Given
    db_file = tmp_path / "ledger.json"
    backup_dir = tmp_path / "backups"
    repo = ExpenseRepository(str(db_file))
    
    # When: Save 12 times
    for i in range(12):
        repo.save(Expense(amount=float(i+1), description=f"Entry {i}"))
        # Tiny delay to ensure unique timestamps if needed, 
        # but st_mtime should differ or rotation sorts by name/time
        time.sleep(0.01) 
    
    # Then: Should only have 10 backups
    backups = os.listdir(str(backup_dir))
    assert len(backups) == 10
