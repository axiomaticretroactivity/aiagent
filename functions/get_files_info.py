import os

def get_files_info(working_directory, directory="."):
    path = os.path.join(working_directory, directory)

    if working_directory not in os.path.abspath(path):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    
    if not os.path.isdir(path):
        return f'Error: "{directory}" is not a directory'
    
    try:
        path_contents = os.listdir(path)
        report = ""

        for item in path_contents:
            item_path = os.path.join(path, item)
            file_size = os.path.getsize(item_path)
            is_dir = os.path.isdir(item_path)
            report += f"- {item}: file_size={file_size} bytes, is_dir={is_dir}\n"

        return report[:-1]
    except Exception as e:
        return f"Error listing files: {e}"