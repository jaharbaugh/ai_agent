import os
import subprocess
from google.genai import types

def run_python_file(working_dir, file_path, args=[]):
        path = os.path.join(working_dir, file_path)
        if not os.path.abspath(path).startswith(os.path.abspath(working_dir)):
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(path):
            return f'Error: File "{file_path}" not found.'
        if not path.endswith('.py'):
            return f'Error: "{file_path}" is not a Python file'
        l = ['python', file_path]
        for arg in args:
             l.append(arg)
        try:
            results = subprocess.run(l, timeout=30, capture_output=True, cwd=working_dir, text=True)
        except Exception as e:
             return f"Error: executing Python file: {e}"
        STDOUT = results.stdout
        STDERR = results.stderr

        if results.returncode !=0:
             return f'''Process exited with code{results.returncode}
             \n STDOUT:{STDOUT} \n STDERR:{STDERR}'''
        if len(STDOUT) == 0 and len(STDERR) == 0:
             return 'No output produced.'
        
        return f'STDOUT:{STDOUT} STDERR:{STDERR}'


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python script with optional arguments.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the Python file to execute.",
            ),
            # Optional: you can add arguments to pass to the script, if desired
            # "args": types.Schema(
            #     type=types.Type.ARRAY,
            #     items=types.Schema(type=types.Type.STRING),
            #     description="Optional arguments to pass to the Python script."
            # )
        },
        required=["file_path"]  # If you add args, consider if it's truly required
    ),
)