import os
from google.genai import types


def write_file(working_directory, file_path, content):
    path = os.path.join(working_directory, file_path)

    if working_directory not in os.path.abspath(path):
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    
    if not os.path.exists(path):
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
        except Exception as e:
            return f"Error creating path: {e}"
    try:
        with open(path, "w") as f:
            f.write(content)
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        print(f"Error writing to file: {e}")


schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes to a file at the specified path, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The path to write the file to, relative to the working directory. If it does not already exist, the file will be created.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The text content to write to the file.",
            ),
        },
    ),
)