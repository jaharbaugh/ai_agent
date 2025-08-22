import os
from google.genai import types


max_chars = 10000

def get_file_content(working_dir, file_path):
    path = os.path.join(working_dir, file_path)
    if not os.path.abspath(path).startswith(os.path.abspath(working_dir)):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(path):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    
    with open(path, 'r') as file:
        file_content_string = file.read(max_chars)
        next_char = file.read(1)
        if next_char:
            return file_content_string + f'[...File "{file_path}" truncated at 10000 characters]'

        return file_content_string
        
schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads and prints the first 10,000 characters of a file.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file to read.",
            ),
        },
        required=["file_path"],
    ),
)