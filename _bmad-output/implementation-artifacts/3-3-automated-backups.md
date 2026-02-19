# Story 3.3: Automated Local Backups

Status: done

<!-- Note: Validation is optional. Run validate-create-story for quality check before dev-story. -->

## Story

As a User,
I want the system to create a dated backup of my ledger file,
so that I can recover my data if the main file is corrupted or deleted.

## Acceptance Criteria

1. **Given** a successful write to the ledger, **When** the write is complete, **Then** the system creates a copy of the `ledger.json` in a `data/backups/` directory named with the current timestamp (e.g., `ledger_20260219_120000.json`).
2. **Given** multiple backups, **When** the backup directory exceeds 10 files, **Then** the system automatically deletes the oldest backup to save local disk space.
3. **Given** a corrupted main file, **When** the system detects a JSON load failure, **Then** it provides clear instructions to the user on how to manually restore the latest backup.

## Tasks / Subtasks

- [x] Implement Backup Logic (AC: 1)
  - [x] Update `src/infrastructure/repository.py` or `src/infrastructure/atomic_storage.py` to trigger a backup after a successful write
  - [x] Create a `backup_data()` helper that copies the main file to `data/backups/` with a timestamped name
- [x] Implement File Rotation Policy (AC: 2)
  - [x] Create a `rotate_backups()` helper that scans the `data/backups/` directory
  - [x] Logic: Sort by creation time, and if count > 10, delete the oldest files
- [x] Implement Error Guidance for Corruption (AC: 3)
  - [x] Update `ExpenseRepository` or `InteractiveShell` to catch JSON decoding errors on startup
  - [x] Display a helpful "Soft-Feedback" message instructing the user to copy the latest file from `data/backups/` back to `data/ledger.json`
- [x] Verify Backups and Rotation (AC: 1, 2)
  - [x] Create `tests/infrastructure/test_backups.py`
  - [x] Write tests to verify:
    - Backup file creation after save
    - Rotation logic (limit to 10 files)
    - Handling of empty/missing backup directory

## Dev Notes

### Architecture Patterns & Constraints
- **Infrastructure Layer**: Backup and rotation logic is fully encapsulated within `AtomicJSONStorage`.
- **Atomicity**: Backups only occur after a successful atomic rename of the main file.
- **Robustness**: Integrated microsecond-precision timestamps to handle high-frequency writes during automation or testing.

### Project Structure Notes
- **Infrastructure**: `src/infrastructure/atomic_storage.py`
- **Data**: `data/backups/` automatically created on first write.

### Latest Tech Information (2026)
- **shutil.copy2**: Used to preserve file timestamps and metadata for backups.
- **os.scandir**: Utilized for efficient directory scanning during the rotation process.

### References
- [Source: _bmad-output/planning-artifacts/epics.md#Story 3.3: Automated Local Backups]

## Dev Agent Record

### Agent Model Used
Gemini 2.0 Flash

### Debug Log References

### Completion Notes List
- Implemented automated timestamped backups triggered by every successful atomic write.
- Built a rolling rotation policy that maintains exactly 10 most recent backups.
- Added data corruption detection at startup with clear recovery guidance for the user.
- Verified backup creation and rotation limits via automated tests in `tests/infrastructure/test_backups.py`.

### File List
- `src/infrastructure/atomic_storage.py`
- `src/interface/cli.py`
- `tests/infrastructure/test_backups.py`
