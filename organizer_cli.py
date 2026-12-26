

import argparse
import sys
import shutil
from pathlib import Path


def organize_files(folder_path):
    folder = Path(folder_path)

    # Check whether folder exists
    if not folder.exists():
        raise FileNotFoundError(
            f"The folder does not exist: {folder}"
        )

    # Check whether path is a directory
    if not folder.is_dir():
        raise NotADirectoryError(
            f"This path is not a folder: {folder}"
        )

    # File categories
    file_types = {
        "Images": [".jpg", ".jpeg", ".png", ".gif"],
        "Documents": [".pdf", ".doc", ".docx", ".txt"],
        "Videos": [".mp4", ".mkv", ".mov"],
        "Audio": [".mp3", ".wav"],
        "Archives": [".zip", ".rar"],
    }

    moved = 0

    # Organize files
    for file in folder.iterdir():

        if not file.is_file():
            continue

        category = "Others"

        for name, extensions in file_types.items():
            if file.suffix.lower() in extensions:
                category = name
                break

        destination_folder = folder / category
        destination_folder.mkdir(exist_ok=True)

        destination = destination_folder / file.name
        counter = 1

        # Handle duplicate filenames
        while destination.exists():
            destination = destination_folder / (
                f"{file.stem}_{counter}{file.suffix}"
            )
            counter += 1

        shutil.move(str(file), str(destination))
        moved += 1

    print(f"Successfully organized {moved} files.")


def main():

    parser = argparse.ArgumentParser(
        description="A safe command-line file organizer."
    )

    parser.add_argument(
        "folder",
        help="Path of the folder to organize"
    )

    args = parser.parse_args()

    try:
        organize_files(args.folder)
        return 0

    except (FileNotFoundError, NotADirectoryError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    except PermissionError:
        print(
            "Error: Permission denied. Check folder permissions.",
            file=sys.stderr
        )
        return 1

    except OSError as error:
        print(
            f"Error: File operation failed: {error}",
            file=sys.stderr
        )
        return 1

    except KeyboardInterrupt:
        print(
            "\nOperation interrupted by user.",
            file=sys.stderr
        )
        return 130


if __name__ == "__main__":
    sys.exit(main())
