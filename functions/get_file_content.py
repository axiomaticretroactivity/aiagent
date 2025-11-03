import os
from functions.config import *

def get_file_content(working_directory, file_path):
    path = os.path.join(working_directory, file_path)

    if working_directory not in os.path.abspath(path):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    
    if not os.path.isfile(path):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    
    try:
        with open(path, "r") as f:
            file_content_string = f.read(MAX_CHARS)
            if len(f.read()) > MAX_CHARS:
                file_content_string += f'...File "{file_path}" truncated at {MAX_CHARS} characters'
            return file_content_string
    except Exception as e:
        return f"Error listing files: {e}"