from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.write_file import write_file
from functions.run_python_file import run_python_file

def test():
    print("Result for main.py:")
    print(run_python_file("calculator", "main.py"))
    print("Result for main.py with args 3+5:")
    print(run_python_file("calculator", "main.py", ["3 + 5"]))
    print("Result for tests.py:")
    print(run_python_file("calculator", "tests.py"))
    print("Result for main.py in project root (should error):")
    print(run_python_file("calculator", "../main.py"))
    print("Result for nonexistent.py (should error):")
    print(run_python_file("calculator", "nonexistent.py"))
    print("Result for lorem.txt (should error):")
    print(run_python_file("calculator", "lorem.txt"))



if __name__ == "__main__":
    test()