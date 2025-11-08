import os
import subprocess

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