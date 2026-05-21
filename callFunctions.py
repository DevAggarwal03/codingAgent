from google.genai import types
from google.genai.types import FunctionCall
from functions import get_file_content, get_file_info, write_file, run_python_file


def callFunction(fnCall: FunctionCall, verbose = True, workingDir = str):
    result = ""
    args = dict(fnCall.args) if fnCall.args else {}
    match fnCall.name:
        case "get_file_info":
            result = get_file_info.get_file_info(workingDir, **args)
        case "get_file_content":
            result = get_file_content.get_file_content(workingDir, **args)
        case "run_python_file":
            result = run_python_file.run_python_file(workingDir, **args)
        case "write_file":
            result = write_file.write_file(workingDir, **args)
        case _:
            return types.Content(
                role="tool",
                parts=[
                    types.Part.from_function_response(
                        name=fnCall.name,
                        response={"error": f"Unknown function: {fnCall.name}"},
                    )
                ],
            )
    
    if result == "":
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=fnCall.name,
                    response={"result": f"no response from {fnCall.name}"}
                )
            ]
        )

    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=fnCall.name,
                response={"result": result},
            )
        ],
    )