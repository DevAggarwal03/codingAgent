import os

def get_file_content(working_directory, file_path):
    try:
        isFileValid = checkFilePath(working_directory, file_path)
        if not isFileValid[0]: 
            return
        
        charLimit = 1000
        abs_file_path = isFileValid[1]
        fileContents = readFile(abs_file_path, charLimit)

        print(f'file contents: {fileContents}')
    except:
        print(f'error while retrieving file contents of file "{file_path}"')

def readFile(path, charLimit):
    fileContents = ''
    with open(path) as f:
        fileContents = f.read(charLimit) 
    return fileContents

def checkFilePath(working_dir, file_path):
    abs_working_dir = os.path.abspath(working_dir)
    abs_file_path = os.path.normpath(os.path.join(abs_working_dir, file_path))
    print(abs_file_path)
    if not os.path.isfile(abs_file_path):
        print(f'Error: No valid file with path "{file_path}" present')
        return [False, None]
    return [True, abs_file_path]