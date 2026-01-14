from os import path

def get_files_info(working_directory, directory="."):
    working_dir_abs = path.abspath(working_directory)
    target_directory = path.normpath(path.join(working_dir_abs, directory))
    valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
    if not valid_target_dir:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    if path.isdir(directory):
        return f'Error: "{directory} is not a directory"'       