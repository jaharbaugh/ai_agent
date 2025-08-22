import os
from google.genai import types

def write_file(working_dir, file_path, content):
    path = os.path.join(working_dir, file_path)
    if not os.path.abspath(path).startswith(os.path.abspath(working_dir)):
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(path):
        dir = os.path.dirname(path)
        try:
            os.makedirs(dir, exist_ok=True)
        except Exception as e:
            return f"Error: {str(e)}"
    try:
        with open(path, 'w') as file:
            file.write(content)

        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f"Error: {str(e)}"

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes content to a file.",
    parameters=types.Schema(
    type=types.Type.OBJECT,
    properties={
        "file_path": types.Schema(
            type=types.Type.STRING,
            description="The path to the file to write to.",
        ),
        "content": types.Schema(
            type=types.Type.STRING,
            description="The content to write or overwrite in the file.",
        ),
    },
    required=["file_path", "content"],
)
)