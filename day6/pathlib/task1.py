from  pathlib import Path

current_folder = Path.cwd()
backup_folder = current_folder/"backup"
if  backup_folder.exists():
    print("Backup folder already exists.")
else:
    backup_folder.mkdir()
    print("Backup folder created successfully.")
    