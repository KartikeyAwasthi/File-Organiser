import os
import shutil
from datetime import datetime

# ─────────────────────────────────────────────
#   FILE ORGANIZER — Kartikey Awasthi
#   Part of python-basics project series
# ─────────────────────────────────────────────

# Extension → Folder mapping
FOLDER_MAP = {
    # Images
    "jpg": "Images", "jpeg": "Images", "png": "Images",
    "gif": "Images", "bmp": "Images", "svg": "Images", "webp": "Images",

    # Videos
    "mp4": "Videos", "mkv": "Videos", "avi": "Videos",
    "mov": "Videos", "wmv": "Videos", "flv": "Videos",

    # Audio
    "mp3": "Audio", "wav": "Audio", "aac": "Audio",
    "flac": "Audio", "ogg": "Audio",

    # Documents
    "pdf": "Documents", "doc": "Documents", "docx": "Documents",
    "txt": "Documents", "ppt": "Documents", "pptx": "Documents",
    "xls": "Documents", "xlsx": "Documents", "odt": "Documents",

    # Code
    "py": "Code", "js": "Code", "html": "Code", "css": "Code",
    "java": "Code", "c": "Code", "cpp": "Code", "ts": "Code",
    "json": "Code", "xml": "Code", "sh": "Code", "r": "Code",

    # Bioinformatics
    "fasta": "Bioinformatics", "fa": "Bioinformatics",
    "fastq": "Bioinformatics", "fq": "Bioinformatics",
    "gb": "Bioinformatics", "gbk": "Bioinformatics",
    "vcf": "Bioinformatics", "sam": "Bioinformatics", "bam": "Bioinformatics",
    "gff": "Bioinformatics", "gtf": "Bioinformatics", "bed": "Bioinformatics",

    # Archives
    "zip": "Archives", "rar": "Archives", "tar": "Archives",
    "gz": "Archives", "7z": "Archives",

    # Data
    "csv": "Data", "tsv": "Data", "sqlite": "Data", "db": "Data",
}


def print_banner():
    print()
    print("═" * 56)
    print("       📁 FILE ORGANIZER — Kartikey Awasthi")
    print("═" * 56)


def print_menu():
    print()
    print("─" * 56)
    print("  MAIN MENU")
    print("─" * 56)
    print("  1. Organize a folder (move files into subfolders)")
    print("  2. Preview organization (dry run — no changes)")
    print("  3. Show extension → folder mapping")
    print("  4. Undo last organization")
    print("  5. Exit")
    print("─" * 56)


def get_category(filename):
    """Return the category folder for a given filename."""
    ext = filename.rsplit(".", 1)[-1].lower() if "." in filename else ""
    return FOLDER_MAP.get(ext, "Others")


def scan_folder(folder_path):
    """Return list of files (not directories) in the given folder."""
    return [
        f for f in os.listdir(folder_path)
        if os.path.isfile(os.path.join(folder_path, f))
        and f != "file_organizer.py"
        and not f.startswith(".")
    ]


def preview_organization(folder_path):
    """Show what WOULD happen without making any changes."""
    files = scan_folder(folder_path)

    if not files:
        print("\n  ⚠️  No files found in this folder.")
        return

    print(f"\n  📋 DRY RUN — Preview for: {folder_path}")
    print("─" * 56)

    category_map = {}
    for f in files:
        cat = get_category(f)
        category_map.setdefault(cat, []).append(f)

    for cat, file_list in sorted(category_map.items()):
        print(f"\n  📂 {cat}/")
        for fname in file_list:
            print(f"     ↳ {fname}")

    print(f"\n  Total files to organize : {len(files)}")
    print(f"  Folders to be created   : {len(category_map)}")


def organize_folder(folder_path):
    """Actually move files into categorized subfolders."""
    files = scan_folder(folder_path)

    if not files:
        print("\n  ⚠️  No files found in this folder.")
        return

    log = []  # for undo
    moved = 0
    skipped = 0
    categories_created = set()

    print(f"\n  🚀 Organizing: {folder_path}")
    print("─" * 56)

    for fname in files:
        cat = get_category(fname)
        dest_folder = os.path.join(folder_path, cat)

        # Create subfolder if it doesn't exist
        os.makedirs(dest_folder, exist_ok=True)
        categories_created.add(cat)

        src = os.path.join(folder_path, fname)
        dest = os.path.join(dest_folder, fname)

        # Handle duplicates
        if os.path.exists(dest):
            base, ext = os.path.splitext(fname)
            timestamp = datetime.now().strftime("%H%M%S")
            fname = f"{base}_{timestamp}{ext}"
            dest = os.path.join(dest_folder, fname)
            print(f"  ⚠️  Duplicate renamed → {fname}")

        shutil.move(src, dest)
        log.append((dest, src))  # (current_path, original_path) for undo
        print(f"  ✅  {fname:35s} → {cat}/")
        moved += 1

    # Save undo log
    log_path = os.path.join(folder_path, ".organizer_undo_log.txt")
    with open(log_path, "w") as f:
        for current, original in log:
            f.write(f"{current}||{original}\n")

    print()
    print("─" * 56)
    print(f"  ✅ Done!")
    print(f"  Files moved    : {moved}")
    print(f"  Folders created: {len(categories_created)}")
    print(f"  Undo log saved : .organizer_undo_log.txt")


def undo_organization(folder_path):
    """Undo the last organization using the log file."""
    log_path = os.path.join(folder_path, ".organizer_undo_log.txt")

    if not os.path.exists(log_path):
        print("\n  ⚠️  No undo log found. Nothing to undo.")
        return

    print("\n  ↩️  Undoing last organization...")
    print("─" * 56)

    restored = 0
    with open(log_path, "r") as f:
        lines = f.readlines()

    for line in lines:
        current, original = line.strip().split("||")
        if os.path.exists(current):
            shutil.move(current, original)
            print(f"  ↩️  Restored: {os.path.basename(original)}")
            restored += 1

    os.remove(log_path)

    # Remove empty subfolders
    for item in os.listdir(folder_path):
        item_path = os.path.join(folder_path, item)
        if os.path.isdir(item_path) and not os.listdir(item_path):
            os.rmdir(item_path)
            print(f"  🗑️  Removed empty folder: {item}/")

    print(f"\n  ✅ Restored {restored} file(s) successfully.")


def show_mapping():
    """Display the extension → folder mapping."""
    print()
    print("─" * 56)
    print("  EXTENSION → FOLDER MAPPING")
    print("─" * 56)

    reverse = {}
    for ext, folder in FOLDER_MAP.items():
        reverse.setdefault(folder, []).append(f".{ext}")

    for folder, exts in sorted(reverse.items()):
        print(f"\n  📂 {folder}")
        print(f"     {', '.join(exts)}")

    print(f"\n  📂 Others")
    print(f"     (any unrecognized extension)")


def main():
    print_banner()

    while True:
        print_menu()
        choice = input("  Enter your choice (1-5): ").strip()

        if choice == "5":
            print("\n  👋 Goodbye! Keep organizing.\n")
            break

        elif choice == "3":
            show_mapping()

        elif choice in ("1", "2", "4"):
            folder = input("\n  Enter folder path to organize: ").strip().strip('"').strip("'")

            if not os.path.isdir(folder):
                print(f"\n  ❌ Invalid path: '{folder}'")
                print("     Please enter a valid folder path.")
                continue

            if choice == "1":
                confirm = input(f"\n  ⚠️  This will MOVE files in:\n  {folder}\n  Continue? (y/n): ").strip().lower()
                if confirm == "y":
                    organize_folder(folder)
                else:
                    print("  Cancelled.")

            elif choice == "2":
                preview_organization(folder)

            elif choice == "4":
                undo_organization(folder)

        else:
            print("\n  ❌ Invalid choice. Please enter 1–5.")


if __name__ == "__main__":
    main()
