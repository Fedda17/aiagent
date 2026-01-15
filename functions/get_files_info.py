from os import path, listdir
from config import  MAX_CHARS

def get_files_info(working_directory, directory="."):
    try:
        working_dir_abs = path.abspath(working_directory)
        target_directory = path.normpath(path.join(working_dir_abs, directory))
        valid_target_dir = path.commonpath([working_dir_abs, target_directory]) == working_dir_abs

        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not path.isdir(target_directory):
            return f'Error: "{directory}" is not a directory'
        items_dir = listdir(target_directory)
        build_info = ""
        for item in items_dir:
            item_path = path.normpath(path.join(target_directory, item))
            item_info = f"- {item}: file_size={path.getsize(item_path)} bytes, is_dir={path.isdir(item_path)}\n"
            build_info += item_info
        return build_info
    except Exception as e:
        return f"Error: cannot read file or directory. {e}"
