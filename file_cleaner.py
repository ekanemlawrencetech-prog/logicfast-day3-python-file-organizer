from pathlib import Path
import shutil
import argparse
import re
from datetime import datetime


# Project folders
PROJECT_DIR = Path(__file__).resolve().parent
SOURCE_DIR = PROJECT_DIR / "sample_files"
DESTINATION_DIR = PROJECT_DIR / "organized"
LOG_FILE = PROJECT_DIR / "automation_log.txt"

# File categories
FILE_TYPES = {
    "Documents": {".pdf", ".doc", ".docx", ".txt", ".rtf", ".ppt", ".pptx"},
    "Images": {".png", ".jpg", ".jpeg", ".gif", ".bmp", ".webp"},
    "Data": {".csv", ".xls", ".xlsx", ".json", ".xml"},
}


def get_category(extension):
    for category, extensions in FILE_TYPES.items():
        if extension in extensions:
            return category
    return "Other"


def clean_filename(filename):
    path = Path(filename)
    name = path.stem.lower()

    name = re.sub(r"\s*\(\d+\)", "", name)
    name = re.sub(r"\bcopy\b", "", name)
    name = re.sub(r"\bfinal\b", "", name)

    name = re.sub(r"[\s-]+", "-", name)
    name = re.sub(r"-+", "-", name)
    name = name.strip("-_.")

    if not name:
        name = "unnamed"

    return name + path.suffix.lower()


def find_destination(folder, filename, source_file, reserved):
    """Find a safe name without overwriting or duplicating on reruns."""
    original_stem = Path(filename).stem
    extension = Path(filename).suffix
    source_content = source_file.read_bytes()

    counter = 0

    while True:
        if counter == 0:
            candidate_name = filename
        else:
            candidate_name = f"{original_stem}-{counter}{extension}"

        candidate = folder / candidate_name

        if candidate.exists():
            if candidate.read_bytes() == source_content:
                return candidate, True

        elif candidate not in reserved:
            return candidate, False

        reserved.add(candidate)
        counter += 1


def main():
    parser = argparse.ArgumentParser(
        description="Organize files safely without deleting originals."
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview changes without copying files."
    )
    args = parser.parse_args()

    if not SOURCE_DIR.exists():
        print(f"Source folder not found: {SOURCE_DIR}")
        return

    files = sorted(
        file for file in SOURCE_DIR.iterdir() if file.is_file()
    )

    if not files:
        print("No files found in the sample_files folder.")
        return

    print("\nLOGICFAST DAY 3 - FILE ORGANIZER")
    print("--------------------------------")

    reserved = set()
    planned_actions = []

    for source_file in files:
        category = get_category(source_file.suffix.lower())
        cleaned_name = clean_filename(source_file.name)
        target_folder = DESTINATION_DIR / category

        target, already_exists = find_destination(
            target_folder, cleaned_name, source_file, reserved
        )

        reserved.add(target)

        if already_exists:
            status = "SKIP - identical copy exists"
        elif args.dry_run:
            status = "PREVIEW - ready to copy"
        else:
            status = "READY TO COPY"

        planned_actions.append((source_file, target, already_exists))
        print(f"{source_file.name} -> {target} [{status}]")

    if args.dry_run:
        print("\nDry run complete. No files were copied.")
        return

    confirmation = input(
        "\nProceed with copying these files? (y/n): "
    ).strip().lower()

    if confirmation != "y":
        print("Operation cancelled. No files were copied.")
        return

    log_entries = [
        f"\nRun started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        "----------------------------------------"
    ]

    for source_file, target, already_exists in planned_actions:
        target.parent.mkdir(parents=True, exist_ok=True)

        if already_exists:
            log_status = "SKIPPED - identical copy already exists"
        else:
            shutil.copy2(source_file, target)
            log_status = "COPIED"

        message = (
            f"{source_file.name} -> "
            f"{target.relative_to(PROJECT_DIR)} [{log_status}]"
        )

        print(message)
        log_entries.append(message)

    log_entries.append("Run completed successfully.")

    with LOG_FILE.open("a", encoding="utf-8") as log:
        log.write("\n".join(log_entries) + "\n")

    print(f"\nFinished. Log saved to: {LOG_FILE}")
    print("Original files were not deleted.")


if __name__ == "__main__":
    main()
