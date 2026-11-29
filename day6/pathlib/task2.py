from  pathlib import Path
current_folder = Path.cwd()
file_path = current_folder/"notes.txt"
if not file_path.exists():
    file_path.touch()
    print("notes.txt created successfully.")
    file_size = file_path.stat().st_size
    file_extension = file_path.suffix
    print("File Name:", file_path.name)
    print("File Size:", file_path,"bytes")
    print("File Extension:", file_extension)
    