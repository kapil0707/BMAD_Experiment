import os
import json
import tempfile
import shutil
import uuid
from datetime import datetime
from tinydb.storages import Storage

class AtomicJSONStorage(Storage):
    """
    Atomic JSON storage for TinyDB that writes to a temporary file 
    before renaming it to the target file. Triggers automatic backups.
    """
    BACKUP_LIMIT = 10

    def __init__(self, path, **kwargs):
        self._path = os.path.abspath(path)
        self.kwargs = kwargs
        # Ensure the directory exists
        self._dir = os.path.dirname(self._path)
        if self._dir and not os.path.exists(self._dir):
            os.makedirs(self._dir)

    def read(self):
        if not os.path.exists(self._path):
            return None
        try:
            with open(self._path, 'r', encoding=self.kwargs.get('encoding', 'utf-8')) as f:
                return json.load(f)
        except (json.JSONDecodeError, UnicodeDecodeError) as e:
            raise RuntimeError(f"Data corruption detected in {self._path}: {e}") from e

    def write(self, data):
        tf = tempfile.NamedTemporaryFile('w', dir=self._dir, delete=False, 
                                        encoding=self.kwargs.get('encoding', 'utf-8'))
        tempname = tf.name
        try:
            json.dump(data, tf, indent=self.kwargs.get('indent', 4))
            tf.flush()
            os.fsync(tf.fileno()) 
            tf.close()
            
            os.replace(tempname, self._path)
            
            self._create_backup()
            self._rotate_backups(limit=self.BACKUP_LIMIT)
        except Exception:
            tf.close()
            if os.path.exists(tempname):
                os.remove(tempname)
            raise

    def _create_backup(self):
        """Creates a dated backup of the ledger file with collision protection."""
        if not os.path.exists(self._path):
            return
            
        backup_dir = os.path.join(self._dir, 'backups')
        if not os.path.exists(backup_dir):
            os.makedirs(backup_dir)
            
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
        # Add short UUID suffix to ensure absolute uniqueness in rapid tests
        unique_suffix = str(uuid.uuid4())[:8]
        filename = os.path.basename(self._path)
        name, ext = os.path.splitext(filename)
        backup_name = f"{name}_{timestamp}_{unique_suffix}{ext}"
        backup_path = os.path.join(backup_dir, backup_name)
        
        shutil.copy2(self._path, backup_path)

    def _rotate_backups(self, limit=10):
        """Keeps only the most recent X backups."""
        backup_dir = os.path.join(self._dir, 'backups')
        if not os.path.exists(backup_dir):
            return
            
        backups = []
        with os.scandir(backup_dir) as it:
            for entry in it:
                if entry.is_file() and entry.name.startswith('ledger_'):
                    backups.append(entry)
        
        # Sort by modification time (oldest first)
        backups.sort(key=lambda e: e.stat().st_mtime)
        
        while len(backups) > limit:
            oldest = backups.pop(0)
            try:
                os.remove(oldest.path)
            except OSError:
                pass

    def close(self):
        pass
