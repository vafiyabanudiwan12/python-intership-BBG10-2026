from pathlib import Path
relative_path = input("Enter a relative file path:")
absolute_path = Path(relative_path).resolve()
print("Relative Path:", relative_path)
print("Absolute Path:", absolute_path)
