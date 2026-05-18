from google.genai import types
from .schema_get_file_info import schema_get_file_info
from .schema_get_file_content import schema_get_file_content
from .schema_write_file import schema_write_file
from .schema_run_python_file import schema_run_python_file


available_functions = types.Tool(
    function_declarations=[schema_get_file_info,
                           schema_run_python_file,
                           schema_get_file_content, 
                           schema_write_file],
)