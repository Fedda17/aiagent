from os import path, listdir
from config import  MAX_CHARS


def get_file_content(working_directory, file_path):
    try:
        working_dir_abs = path.abspath(working_directory)
        target_file = path.normpath(path.join(working_dir_abs, file_path))
        valid = path.commonpath([working_dir_abs, target_file]) == working_dir_abs
        if not valid:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not path.isfile(target_file):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        with open(file_path, "r") as f:
            file_content_string = f.read(MAX_CHARS)
            if f.read(1):
                file_content_string += f'[...File "{file_path}" truncated at {MAX_CHARS}]'
    except Exception as e:
        return f"Error: cannot read file or directory. {e}"
