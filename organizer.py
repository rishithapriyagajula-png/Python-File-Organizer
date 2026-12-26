from pathlib import Path
import shutil

def organize_files(folder_path):
    folder = Path(folder_path).expanduser()

    if not folder.exists() or not folder.is_dir():
        print("Folder not found. Please check the path.")
        return

    file_types = {
        "Images": [".jpg", ".jpeg", ".png", ".gif"],
        "Documents": [".pdf", ".doc", ".docx", ".txt"],
        "Videos": [".mp4", ".mkv", ".mov"],
        "Audio": [".mp3", ".wav"],
        "Archives": [".zip", ".rar"],
    }

    for file in folder.iterdir():
        if not file.is_file():
            continue

        # Do not move this Python script.
        if file.resolve() == Path(__file__).resolve():
            continue

        category = "Others"

        for name, extensions in file_types.items():
            if file.suffix.lower() in extensions:
                category = name
                break

        destination_folder = folder / category
        destination_folder.mkdir(exist_ok=True)

        destination = destination_folder / file.name

        # Avoid overwriting files with the same name.
        counter = 1
        while destination.exists():
            destination = destination_folder / (
                f"{file.stem}_{counter}{file.suffix}"
            )
            counter += 1

        shutil.move(str(file), str(destination))
        print(f"Moved {file.name} to {category}")

    print("File organization completed!")


if __name__ == "__main__":
    path = input("Enter the folder path to organize: ")
    organize_files(path)