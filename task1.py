import argparse
import pathlib


def copy_file(source, destination):
    try:
        with open(source, 'rb') as source_file:
            with open(destination, 'wb') as dest_file:
                dest_file.write(source_file.read())
    except FileNotFoundError as exc:
        raise FileNotFoundError(f"Source file '{source}' not found.") from exc
    except PermissionError as exc:
        raise PermissionError(f"Permission denied for file '{source}' or '{destination}'.") from exc
    except OSError as e:
        raise OSError(f"Error copying file from '{source}' to '{destination}': {e}") from e


def create_directory(path):
    try:
        pathlib.Path(path).mkdir(parents=True, exist_ok=True)
    except Exception as e:
        print(f"Error creating directory '{path}': {e}")


def walk_directory_recursive(directory, callback=print):
    for path in pathlib.Path(directory).iterdir():
        if path.is_dir():
            walk_directory_recursive(path, callback)
        elif path.is_file():
            callback(path)


def copy_file_to_target(target_dir):
    def copier(file_path):
        extension = file_path.suffix.lower()
        if not extension:
            print(f"Skipping file '{file_path}' due to missing extension.")
            return
        destination_dir = target_dir / extension.strip('.')
        create_directory(destination_dir)
        try:
            copy_file(file_path, destination_dir / file_path.name)
            print(f"Copied '{file_path}' to '{destination_dir / file_path.name}'")
        except (FileNotFoundError, PermissionError, OSError) as e:
            print(f"Failed to copy '{file_path}': {e}")
    return copier


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input_dir", help="Path to the input directory")
    parser.add_argument("output_dir", nargs='?', help="Path to the output directory", default="dist")
    args = parser.parse_args()

    input_dir = pathlib.Path(args.input_dir)
    output_dir = pathlib.Path(args.output_dir)

    print(f"Input Directory: {input_dir.resolve()}")
    print(f"Output Directory: {output_dir.resolve()}")

    if not input_dir.is_dir():
        print(f"The input path '{input_dir}' is not a valid directory.")
        return

    try:
        walk_directory_recursive(input_dir, copy_file_to_target(output_dir))
    except Exception as e:
        print(f"Error occurred while processing files: {e}")

if __name__ == "__main__":
    main()
