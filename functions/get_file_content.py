import os
from functions.config import *
from google.genai import types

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
    

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads a file at the specified path, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to read a file from, relative to the working directory.",
            ),
        },
    ),
)