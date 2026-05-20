from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "python_file_path": types.Schema(
                type=types.Type.STRING,
                description="file path to a python file inside the working directory that is suppose to be executed, relative to the working directory (default is the working directory itself)",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                ),
                description="contains arguments that are to be passed while executing the python file. This parametere is optional"
            )
        },
    ),
)