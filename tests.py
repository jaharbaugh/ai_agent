from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.write_file import write_file
from functions.run_python import run_python_file
if __name__ == "__main__":
    
    print("Running 'main.py':")
    result1 = run_python_file('calculator', 'main.py')
    print(result1)

    print("Running 'main.py' with arguments:")
    result2 = run_python_file('calculator', 'main.py', ["3 + 5"])
    print(result2)

    print("Running for 'tests.py':")
    result3 = run_python_file('calculator', 'tests.py')
    print(result3)

    print("Running for '../main.py':")
    result4 = run_python_file('calculator', '../main.py')
    print(result4)

    print("Running for 'nonexistent.py':")
    result5 = run_python_file('calculator', 'nonexistent.py')
    print(result5)

