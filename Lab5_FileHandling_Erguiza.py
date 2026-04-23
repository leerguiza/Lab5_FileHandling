from pathlib import Path

# output_dir = Path.home()/"Documents"/"PythonFiles"
# output_dir.mkdir(exist_ok=True)
# file_path = output_dir / "Erguiza_Activity_5.txt"
# with open(file_path, "w", encoding="utf-8") as file:
#     file.write("Hello, Welcome to Python Programming!\n")
#     file.write("File saved safely with pathlib.")
#     file.write("Python makes file handling easy!")
#     print(f"File saved to: {file_path.resolve()}")

# if file_path.exists():
#     with open(file_path, "r", encoding="utf-8") as file:
#         content = file.read()
#     print("File content:\n", content)   

# with open(file_path, "r", encoding="utf-8") as file:
#     for line_number, line in enumerate(file, 1):
#         print(f"Line {line_number}: {line.strip()}")

# with open(file_path, "a", encoding="utf-8") as file:
#     file.write("\nThis line was added!")

# print("Data appended successfully.")

# # Step 1: Import additional libraries
# from pathlib import Path
# from datetime import datetime
# import shutil

# # Step 2: Define working directory
# backup_dir = Path.home() / "Documents" / "PythonFiles"
# backup_dir.mkdir(exist_ok=True)

# # Step 3: Define a function to write a file with backup
# def write_with_backup(filename: str, content: str):
#     file_path = backup_dir / filename

#     # Create backup if file exists
#     if file_path.exists():
#         timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
#         # Try It 1: Added "Erguiza" to the backup filename format
#         backup_path = file_path.with_name(f"{file_path.stem}_Erguiza_backup_{timestamp}{file_path.suffix}")
#         shutil.copy2(file_path, backup_path)
#         print(f"Backup saved: {backup_path.name}")

#         # Try It 3: Let user choose to overwrite or append
#         choice = input("File already exists. Overwrite or append? (o/a): ").strip().lower()
#         if choice == "a":
#             with open(file_path, "a", encoding="utf-8") as file:
#                 file.write("\n" + content)
#             print(f"Content appended to: {file_path.name}")
#         else:
#             with open(file_path, "w", encoding="utf-8") as file:
#                 file.write(content)
#             print(f"File overwritten: {file_path.name}")
#     else:
#         # File doesn't exist yet, just create it
#         with open(file_path, "w", encoding="utf-8") as file:
#             file.write(content)
#         print(f"File saved: {file_path.name}")

# # Step 4: Define a function to read the file content
# def read_file(filename: str):
#     file_path = backup_dir / filename
#     with open(file_path, "r", encoding="utf-8") as file:
#         content = file.read()
#     return content

# # Try It 2: New function that lists only backups for a specific filename
# def list_backups(filename: str):
#     stem = Path(filename).stem
#     suffix = Path(filename).suffix
#     backups = list(backup_dir.glob(f"{stem}_Erguiza_backup_*{suffix}"))
#     if backups:
#         print(f"\nBackups found for '{filename}':")
#         for b in sorted(backups):
#             print(f"  - {b.name}")
#     else:
#         print(f"\nNo backups found for '{filename}'.")

# # Step 5: Run demonstration
# print("=== File Operations Demo ===")

# print("\n1. Creating new file:")
# write_with_backup("demo.txt", "Initial content")

# print("\n2. Updating file (with backup):")
# write_with_backup("demo.txt", "Updated content")

# print("\n3. Reading file:")
# print(read_file("demo.txt"))

# print("\n4. Listing ALL backups in folder:")
# for backup in backup_dir.glob("*backup*"):
#     print("-", backup.name)

# print("\n5. Listing backups for demo.txt only:")
# list_backups("demo.txt")

# Step 1: Import required modules
from pathlib import Path
from datetime import datetime
import shutil

# Step 2: Change working directory to Erguiza_Activity_5
backup_dir = Path.home() / "Documents" / "Erguiza_Activity_5"
backup_dir.mkdir(exist_ok=True)  # Create folder if it doesn't exist

# Step 3: Define the menu-driven file manager
def file_manager():
    file_name = input("Enter filename (e.g., notes.txt): ")
    file_path = backup_dir / file_name

    while True:
        print("\n--- MENU ---")
        print("1. Write to file")
        print("2. Append to file")
        print("3. Read file")
        print("4. Backup file")
        print("5. List all backups")  # Try It: 6th menu option
        print("6. Exit")

        choice = input("Choose an option (1-6): ")

        if choice == "1":
            content = input("Enter content to write:\n")
            with open(file_path, "w", encoding="utf-8") as f:
                f.write(content)
            print("File written successfully.")

        elif choice == "2":
            more = input("Enter content to append:\n")
            with open(file_path, "a", encoding="utf-8") as f:
                f.write("\n" + more)
            print("Content appended.")

        elif choice == "3":
            if file_path.exists():
                with open(file_path, "r", encoding="utf-8") as f:
                    print("\nFile Content:\n", f.read())
            else:
                print("File not found.")

        elif choice == "4":
            if file_path.exists():
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                # Try It: Added Erguiza surname to backup filename
                backup_file = file_path.with_name(
                    f"{file_path.stem}_Erguiza_backup_{timestamp}{file_path.suffix}"
                )
                shutil.copy2(file_path, backup_file)
                print(f"Backup created: {backup_file.name}")
            else:
                print("Cannot backup. File does not exist.")

        # Try It: Option 5 - List all backup files
        elif choice == "5":
            backups = list(backup_dir.glob("*Erguiza_backup*"))
            if backups:
                print("\n--- All Backup Files ---")
                for b in sorted(backups):
                    print(f"  - {b.name}")
            else:
                print("No backup files found.")

        elif choice == "6":
            print("Exiting the file manager.")
            break

        else:
            print("Invalid choice. Please try again.")

# Step 4: Run the menu-driven tool
if __name__ == "__main__":
    file_manager()