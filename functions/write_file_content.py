import os
from google.genai import types


"""
    sample input: 
    "calculator", "lorem.txt", "wait, this isn't lorem ipsum"
    "calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"
    "calculator", "/tmp/temp.txt", "this should not be allowed"

    helpful library functions:
    os.path.exists
    os.makedirs
    os.path.dirname

    1. get abspath of working directory, ie
        working_directory = "calculator"
        abs_working_directory = /home/ccansler/Workspace/github.com/chriscansler/aiagent/calculator

    2. define a target_file by combining abs_working_directory and file_path, ie

        Case #1:
        abs_working_directory = /home/ccansler/Workspace/github.com/chriscansler/aiagent/calculator
        file_path = "lorem.txt"
        target_file = /home/ccansler/Workspace/github.com/chriscansler/aiagent/calculator/lorem.txt

        Case #2:
        abs_working_directory = /home/ccansler/Workspace/github.com/chriscansler/aiagent/calculator
        file_path = "pkg/morelorem.txt"
        target_file = /home/ccansler/Workspace/github.com/chriscansler/aiagent/calculator/pkg/morelorem.txt

        Case #3
        abs_working_directory = /home/ccansler/Workspace/github.com/chriscansler/aiagent/calculator
        file_path = "/tmp/temp.txt"
        target_file = "/tmp/temp.txt"

"""
def write_file(working_directory, file_path, content):
    abs_working_dir = os.path.abspath(working_directory)
    abs_file_path = os.path.abspath(os.path.join(working_directory, file_path))

    if not abs_file_path.startswith(abs_working_dir):
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    
    if not os.path.exists(abs_file_path):
        try:
            my_dir = os.path.dirname(abs_file_path)
            os.makedirs(my_dir,exist_ok=True)
        except Exception as e:
            return f"Error creating directory: {e}"
        
    if os.path.exists(abs_file_path) and os.path.isdir(abs_file_path):
        return f'Error: "{file_path}" is a directory, not a file'

    try:
        with open(abs_file_path, "w") as f:
            f.write(content)
                
        return (
            f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
        )
    except Exception as e:
        return f"Error writing file: {e}"
    
schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Write to a file in the specified relative directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The name of the file you want to write to"
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content you want to write to the file."
            )
        },
    ),
)

   # result = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")

    
