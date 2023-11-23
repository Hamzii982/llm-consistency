import os
import shutil


def create_folder(path: str):
    if not os.path.exists(path):
        os.makedirs(path)


def delete_folder(folder_path):
    if os.path.exists(folder_path) and os.path.isdir(folder_path):
        shutil.rmtree(folder_path)


def delete_file(file_path):
    if os.path.exists(file_path) and os.path.isfile(file_path):
        os.remove(file_path)


def write_and_format(program_path: str, program: str):
    with open(program_path, 'w') as cached_program:
        cached_program.write(program)
    os.system('black -q ' + program_path)  # format the cached file


def get_result_file_content(path: str) -> str | None:
    if os.path.isfile(path):
        with open(path, 'r') as cached_result:
            file_content = cached_result.read()
            try:
                if '# Driver Code Starts' in file_content:
                    index_driver_code = file_content.index('# Driver Code Starts')
                    return file_content[:index_driver_code]
                if 'if __name__ == "__main__":' in file_content:
                    index_main = file_content.index('if __name__ == "__main__":')
                    return file_content[:index_main]
                index = file_content.index('\n\n# Result cached on:')
                return file_content[:index]
            except ValueError:
                return file_content
    return None
