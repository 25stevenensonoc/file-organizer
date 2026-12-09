"""File Organizer - sorts a messy folder into subfolders by file type.
Usage: python file_organizer.py "C:\\Users\\you\\Downloads"
"""
import shutil, sys
from pathlib import Path

GROUPS = {
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".heic"},
    "Documents": {".pdf", ".docx", ".doc", ".txt", ".pptx"},
    "Spreadsheets": {".xlsx", ".xls", ".csv"},
    "Videos": {".mp4", ".mov", ".avi"},
    "Archives": {".zip", ".rar", ".7z"},
    "Installers": {".exe", ".msi", ".dmg"},
}

def organize(folder):
    folder = Path(folder)
    moved = {}
    for f in folder.iterdir():
        if not f.is_file():
            continue
        group = next((g for g, exts in GROUPS.items() if f.suffix.lower() in exts), "Other")
        dest = folder / group
        dest.mkdir(exist_ok=True)
        target = dest / f.name
        n = 1
        while target.exists():
            target = dest / f"{f.stem} ({n}){f.suffix}"; n += 1
        shutil.move(str(f), target)
        moved[group] = moved.get(group, 0) + 1
    for g, c in sorted(moved.items()):
        print(f"{g:<13} {c} files")
    print(f"Total moved:  {sum(moved.values())}")
    return moved

if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python file_organizer.py <folder>")
    organize(sys.argv[1])
