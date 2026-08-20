import os
from pathlib import Path
from datetime import datetime


def scan_directory(directory):
    files_data = []

    for root, dirs, files in os.walk(directory):
        for file in files:
            try:
                file_path = Path(root) / file

                file_info = {
                    "name": file,
                    "path": str(file_path),
                    "size": file_path.stat().st_size,
                    "extension": file_path.suffix.lower(),
                    "last_modified": datetime.fromtimestamp(
                        file_path.stat().st_mtime
                    ).strftime("%Y-%m-%d %H:%M:%S")
                }

                files_data.append(file_info)

            except (PermissionError, FileNotFoundError):
                continue

    return files_data


if __name__ == "__main__":
    folder_path = input("Enter the folder path to scan: ")

    if os.path.exists(folder_path):
        results = scan_directory(folder_path)

        print(f"\nTotal files found: {len(results)}\n")

        for file in results[:10]:
            print(file)

    else:
        print("Invalid folder path.")
