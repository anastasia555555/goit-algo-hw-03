import argparse
import shutil
from pathlib import Path


def copy_and_sort(src: Path, dest: Path) -> None:
    """
    Рекурсивно обходить директорію src та копіює файли у dest,
    сортуючи їх за розширенням.
    """
    try:
        for item in src.iterdir():
            if item.is_dir():
                copy_and_sort(item, dest)
            elif item.is_file():
                ext = item.suffix.lower().lstrip('.') or 'no_extension'
                target_dir = dest / ext
                target_dir.mkdir(parents=True, exist_ok=True)
                shutil.copy2(item, target_dir / item.name)
    except PermissionError as e:
        print(f"Немає доступу: {e}")
    except FileNotFoundError as e:
        print(f"Файл або директорія не знайдені: {e}")
    except Exception as e:
        print(e)


def main():
    parser = argparse.ArgumentParser(
        description="Рекурсивне копіювання файлів з сортуванням за розширенням"
    )
    parser.add_argument("source", help="Шлях до вихідної директорії")
    parser.add_argument(
        "destination",
        nargs="?",
        default="dist",
        help="Шлях до директорії призначення (за замовчуванням: dist)",
    )

    args = parser.parse_args()

    src_path = Path(args.source)
    dest_path = Path(args.destination)

    if not src_path.exists() or not src_path.is_dir():
        print("Вихідна директорія не існує або не є директорією")
        return

    dest_path.mkdir(parents=True, exist_ok=True)
    copy_and_sort(src_path, dest_path)

    print("Копіювання та сортування завершено")


if __name__ == "__main__":
    main()
