# Python File Organizer CLI

## Project Description
Python File Organizer CLI is a command-line application that automatically organizes files into different folders based on their file extensions.

It helps users maintain a clean and organized directory.

## Features
- Automatically organizes files into categories.
- Supports Images, Documents, Videos, Audio and Archives.
- Moves unknown file types into an Others folder.
- Checks whether the given folder exists.
- Handles invalid folder paths.
- Prevents overwriting files with duplicate names.
- Displays helpful error messages.
- Supports command-line help.
- Handles user interruption (Ctrl+C).

## Technologies Used
- Python
- argparse
- pathlib
- shutil
- sys

## Project Structure

```text
python-file-organizer/
│
├── organizer.py
├── organizer_gui.py
├── organizer_cli.py
└── README.md
```

## How to Run

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the project folder

```bash
cd python-file-organizer
```

### 3. Run the CLI application

```bash
python organizer_cli.py "PATH_TO_YOUR_FOLDER"
```

Example:

```bash
python organizer_cli.py "C:\Users\Chand\Desktop\Test"
```

## Help Command

```bash
python organizer_cli.py --help
```

## Error Handling

The application handles:
- Missing folders
- Invalid directory paths
- Permission errors
- File operation errors
- Keyboard interruption

## Exit Codes

| Exit Code | Meaning |
|---|---|
| 0 | Successful execution |
| 1 | File or folder operation error |
| 2 | Invalid command-line arguments |
| 130 | User interrupted the operation |

## Author
Python Development Internship Project

## Conclusion
This project demonstrates Python programming, file handling, command-line argument parsing, exception handling and automation.