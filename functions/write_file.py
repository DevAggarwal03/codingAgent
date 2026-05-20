import os

def write_file(working_directory, file_path, content):
    try:
        [isValidPath, abs_file_path] = checkFilePath(working_dir=working_directory, file_path=file_path)
        if not isValidPath:
            return ""
        os.makedirs(os.path.dirname(abs_file_path), exist_ok=True)
        response = writeContent(abs_file_path, content)
        
        return response
    except:
        print(f'Error: something went wrong while writing to the file')
        return ""

def writeContent(path, content):
    try:
        char_written = 0
        with open(path, "w") as f:
            char_written = f.write(content)
        response = f'Number of characters written: {char_written}'
        return response
    except Exception as e:
        print(f'Error: not able to write: {e}')
        return ""

def checkFilePath(working_dir, file_path):
    abs_working_dir = os.path.abspath(working_dir)
    abs_file_path = os.path.normpath(os.path.join(abs_working_dir, file_path))
    # commonFilePath = os.path.commonpath([abs_working_dir, abs_file_path])
    # if not commonFilePath == abs_working_dir :
    #     print(f'Error: No valid file with path "{file_path}" present')
    #     return [False, None]
    return [True, abs_file_path]