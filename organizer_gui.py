import tkinter as tk
from tkinter import filedialog, messagebox
from pathlib import Path
import shutil

selected_folder = None

file_types = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".doc", ".docx", ".txt"],
    "Spreadsheets": [".xls", ".xlsx", ".csv"],
    "Presentations": [".ppt", ".pptx"],
    "Videos": [".mp4", ".mkv", ".mov"],
    "Audio": [".mp3", ".wav"],
    "Archives": [".zip", ".rar"],
}


def choose_folder():
    global selected_folder

    folder = filedialog.askdirectory(
        title="Select Folder to Organize"
    )

    if folder:
        selected_folder = Path(folder)
        folder_label.config(text=str(selected_folder))


def organize_files():
    if selected_folder is None:
        messagebox.showwarning(
            "Warning", "Please select a folder first."
        )
        return

    confirm = messagebox.askyesno(
        "Confirm",
        "Are you sure you want to organize these files?"
    )

    if not confirm:
        return

    count = 0

    for file in selected_folder.iterdir():
        if not file.is_file():
            continue

        if file.resolve() == Path(__file__).resolve():
            continue

        category = "Others"

        for name, extensions in file_types.items():
            if file.suffix.lower() in extensions:
                category = name
                break

        destination_folder = selected_folder / category
        destination_folder.mkdir(exist_ok=True)

        destination = destination_folder / file.name

        number = 1
        while destination.exists():
            destination = destination_folder / (
                f"{file.stem}_{number}{file.suffix}"
            )
            number += 1

        try:
            shutil.move(str(file), str(destination))
            count += 1
        except OSError as error:
            messagebox.showerror("File Error", str(error))
            return

    messagebox.showinfo(
        "Success",
        f"Organization completed!\n\n{count} files organized."
    )


# Create application window
root = tk.Tk()
root.title("My File Organizer")
root.geometry("550x300")
root.resizable(False, False)

title = tk.Label(
    root,
    text="MY FILE ORGANIZER",
    font=("Arial", 20, "bold")
)
title.pack(pady=20)

select_button = tk.Button(
    root,
    text="Select Folder",
    font=("Arial", 12),
    command=choose_folder
)
select_button.pack(pady=10)

folder_label = tk.Label(
    root,
    text="No folder selected",
    wraplength=480
)
folder_label.pack(pady=10)

organize_button = tk.Button(
    root,
    text="ORGANIZE FILES",
    font=("Arial", 13, "bold"),
    bg="lightgreen",
    command=organize_files
)
organize_button.pack(pady=20)

root.mainloop()