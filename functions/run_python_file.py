import os
import subprocess

def run_python_file(working_directory, python_file_path, args=None):
    [isValid, abs_file_path] = checkPathValidity(working_directory, python_file_path)
    if not isValid:
        return ""
    command = ['python', abs_file_path]
    if not args == None:
        command.extend(args)
    
    try:
        completed_process = subprocess.run(command, text=True, stderr=subprocess.PIPE, stdout=subprocess.PIPE, cwd=os.path.relpath(working_directory))
        output = ""
        if not completed_process.returncode == 0:
            output += f'RETURN_CODE: {completed_process.returncode} \n'
        if len(completed_process.stdout) > 0:
            output += f'STDOUT: {completed_process.stdout}'
        else:
            output += f'STDOUT: No standard output was produced \n'
        if len(completed_process.stderr) > 0:
            output += f'STD_ERR: {completed_process.stderr}'
        else:
            output += f'STD_ERR: No standard error produced \n'

        return output
    except Exception as e:
        print(f'Error: error while running the {python_file_path} file: {e}')
        return ""


def checkPathValidity(working_dir, file_path):
    abs_working_dir = os.path.abspath(working_dir)
    # abs_file_path = os.path.abspath(file_path)
    abs_file_path = os.path.normpath(os.path.join(abs_working_dir, file_path))
    # isPathValid = (os.path.commonpath([abs_working_dir, abs_file_path]) == abs_working_dir)
    # if not isPathValid:
    #     print(f'Error: "{file_path}" is not a valid file path')
    #     return [False, None]
    if not os.path.isfile(abs_file_path):
        print(f'Error: No file with name "{os.path.split(abs_file_path)[1]}" exists')
        return [False, None]
    if not abs_file_path.endswith('.py'):
        print(f'Error: "{os.path.split(abs_file_path)[1]}" is not a python file')
        return [False, None]
    return [True, abs_file_path]
    