import os

def get_file_info(working_directory, directory="."):
    try:
        abs_working_dir = os.path.abspath(working_directory)
        abs_target_dir = os.path.normpath(os.path.join(abs_working_dir, directory))
        if not os.path.isdir(abs_target_dir):
            print(f'Error: "{directory}" is not a vaide directory')
            return ""   
        
        contents = os.listdir(abs_target_dir)

        response = ""

        for content in contents:
            name = content
            file_size = os.path.getsize(os.path.join(abs_target_dir,content))
            is_dir = os.path.isdir(os.path.join(abs_target_dir,content))
            response += f'- {name}: file_size: {file_size} bytes, is_dir: {is_dir}\n'

        return response
    except Exception as e:
        print(f'Error: something went wrong while getting file info: {e}')
        return ""