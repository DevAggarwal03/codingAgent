import os

def get_file_info(working_directory, directory="."):
    try:
        abs_working_dir = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(abs_working_dir, directory))
        is_valide_path = os.path.commonpath([target_dir, abs_working_dir]) == abs_working_dir
        if not is_valide_path:
            print(f'Error: Cannot list "{directory}" as it is outside the permitted working directory')
            return
        if not os.path.isdir(target_dir):
            print(f'Error: "{directory}" is not a vaide directory')
            return        
        
        contents = os.listdir(target_dir)

        for content in contents:
            name = content
            file_size = os.path.getsize(os.path.join(target_dir,content))
            is_dir = os.path.isdir(os.path.join(target_dir,content))
            print(f'- {name}: file_size: {file_size} bytes, is_dir: {is_dir}')            

    except:
        print(f'Error: something went wrong while getting file info')
        return