from zipfile import ZipFile
from pathlib import Path
import os



def load_input(file_path, output_path="data/extracted/"):
    input_path = Path(file_path)
    os.makedirs(output_path, exist_ok=True)

    image_paths = []
    if input_path.suffix == ".zip":
        with ZipFile(input_path, 'r') as zip_ref:
            zip_ref.extractall(output_path)

            for file in Path(output_path).rglob("*"):
                if file.suffix.lower() in [".jpg", ".jpeg", ".png"]:
                    image_paths.append(str(file))
    elif input_path.is_dir():
        for file in input_path.rglob("*"):
            if file.suffix.lower() in [".jpg", ".jpeg", ".png"]:
                image_paths.append(str(file))
    else:
        image_paths.append(str(input_path))
    return image_paths

if __name__ == "__main__":
    import sys
    from pathlib import Path
    if len(sys.argv) > 1:
        file_path = sys.argv[1]
    else:
        print("Usage: python loader.py <input_file_or_folder>")
        sys.exit(1)

    if not Path(file_path).exists():
        print(f"Error: '{file_path}' does not exist.")
        sys.exit(1)

    image_paths = load_input(file_path)
    print("Found image paths:")
    print(image_paths)