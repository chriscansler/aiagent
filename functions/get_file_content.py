import os
from config import MAX_CHARS
from google.genai import types

def get_file_content(working_directory, file_path):
    abs_working_dir = os.path.abspath(working_directory)
    target_file = os.path.abspath(os.path.join(working_directory, file_path))

    if not target_file.startswith(abs_working_dir):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

    if not os.path.isfile(target_file):
        return f'Error: File not found or is not a regular file: "{file_path}"'

    try:
        file_content_string = ""
        with open(target_file, "r") as f:
            file_content_string = f.read(MAX_CHARS)

        if len(file_content_string) >= MAX_CHARS:
            file_content_string += f'\n[...File "{file_path}" truncated at 10000 characters]'

        return file_content_string
        
    except Exception as e:
        return f"Error reading files: {e}"
    
schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Read a file and print out the contents.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "working_directory": types.Schema(
                type=types.Type.STRING,
                description="The directory the file is in. It should be relative.",
            ),
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file to read, preferably with an extention, like test.txt or something"
            )
        },
    ),
)

    

