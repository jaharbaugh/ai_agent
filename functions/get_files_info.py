import os
from google.genai import types

def get_files_info(working_dir, dir="."):
    path = os.path.join(working_dir, dir)

    if not os.path.abspath(path).startswith(os.path.abspath(working_dir)):
        return(f'Error: Cannot list "{dir}" as it is outside the permitted working directory')
    
    dir_list=[]

    if not os.path.isdir(path):
        return(f'Error: "{dir}" is not a directory')


    try:
        for file in os.listdir(path):
            name = os.path.join(path, file)
            size = os.path.getsize(name)
            directory = os.path.isdir(name)

            meta_data = f"- {file}: file_size={size}, is_dir={directory}"
            dir_list.append(meta_data)

        return "\n".join(dir_list)
    except Exception as e:
        return f"Error: {str(e)}"
    
schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "dir": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)