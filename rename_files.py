"""
Переименование файлов в папке по порядку: file_001, file_002, ...

Использование:
    python rename_files.py [ПАПКА] [--prefix ИМЯ] [--start N] [--dry-run]

Пример:
    python rename_files.py C:\photos --prefix photo
"""

import argparse
from pathlib import Path


def rename_files(folder: Path, prefix: str = "file",
                 start: int = 1, dry_run: bool = False) -> int:
    """Переименовывает файлы в folder в порядке сортировки по имени.

    Возвращает количество обработанных файлов.
    """
    files = sorted(p for p in folder.iterdir() if p.is_file())
    width = max(2, len(str(start + len(files) - 1)))
    count = 0

    for i, path in enumerate(files, start=start):
        new_path = folder / f"{prefix}_{i:0{width}d}{path.suffix}"
        if new_path == path or new_path.exists():
            print(f"Пропуск (имя занято): {new_path.name}")
            continue
        if dry_run:
            print(f"[dry-run] {path.name} -> {new_path.name}")
        else:
            path.rename(new_path)
            print(f"{path.name} -> {new_path.name}")
        count += 1
    return count


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Переименование файлов в папке по порядку.")
    parser.add_argument("folder", nargs="?", type=Path, default=Path("."),
                        help="папка с файлами (по умолчанию — текущая)")
    parser.add_argument("--prefix", default="file",
                        help="префикс новых имён (по умолчанию: file)")
    parser.add_argument("--start", type=int, default=1,
                        help="номер первого файла (по умолчанию: 1)")
    parser.add_argument("--dry-run", action="store_true",
                        help="показать результат без переименования")
    args = parser.parse_args()

    if not args.folder.is_dir():
        parser.error(f"папка не найдена: {args.folder}")

    count = rename_files(args.folder, args.prefix, args.start, args.dry_run)
    print(f"Готово. Обработано файлов: {count}")


if __name__ == "__main__":
    main()