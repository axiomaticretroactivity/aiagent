import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=[]):
    path = os.path.join(working_directory, file_path)
    
    if working_directory not in os.path.abspath(path):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    
    if not os.path.exists(path):
        return f'Error: File "{file_path}" not found.'
    
    if not path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'
    
    try:
        process_args = ["python3", path] + args
        report = ""
        process = subprocess.run(process_args, text=True, timeout=30, capture_output=True, cwd=working_directory)
        if process.stderr or process.stdout:
            report += f"STDOUT: {process.stdout}\nSTDERR: {process.stderr}"
        else:
            report += "No output produced."
        if process.returncode != 0:
            report += f"Process exited with code {process.returncode}"
        return report
    except Exception as e:
        return f"Error: executing Python file: {e}"
    

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a Python file at the given file path, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to run a Python file from, relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="A list of arguments to run the specified Python file with.",
                items=types.Schema(
                        type=types.Type.STRING,
                        description="An optional argument to be passed to the file to be run."
                    )
            ),
        },
    ),
)