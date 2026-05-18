from google.genai import types

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="prints the contents of a file with a limit of 1000 characters",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="file path to get content from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)