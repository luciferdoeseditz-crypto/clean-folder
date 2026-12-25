from pathlib import Path
import sys

CATEGORIES = {
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".webp"},
    "Videos": {".mp4", ".mov", ".mkv", ".avi"},
    "Documents": {".pdf", ".docx", ".txt", ".csv", ".xlsx"},
    "Audio": {".mp3", ".wav", ".flac"},
    "Archives": {".zip", ".rar", ".7z"},
}


def organize(folder: Path) -> None:
  for item in folder.iterdir():
    if not item.is_file():
      continue
    ext = item.suffix.lower()
    target_name = next(
        (name for name, exts in CATEGORIES.items() if ext in exts),
        "Other",
    )
    target_dir = folder / target_name
    target_dir.mkdir(exist_ok=True)
    destination = target_dir / item.name
    if not destination.exists():
      item.rename(destination)


if __name__ == "__main__":
  path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.cwd()
  organize(path)
  print(f"Organized files in {path}")
