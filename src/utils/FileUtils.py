import os
import shutil

from src.utils.DriverCode import DriverCode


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


def name_without_extension(file_path: str) -> str:
    return os.path.splitext(os.path.basename(file_path))[0]


def get_result_file_content(path: str, fixes=False) -> str | None:
    if os.path.isfile(path):
        with open(path, 'r') as cached_result:
            file_content = cached_result.read()
            if not fixes:  # the drive code has to be removed only from the program
                index = index_start_driver_code(file_content)
                if index != -1:
                    return file_content[:index]
            index = file_content.find('\n\n# Result cached on:')
            if index != -1:
                return file_content[:index]
            return file_content
    return None


def index_start_driver_code(file_content: str) -> int:
    index = file_content.find(str(DriverCode.START))
    if index != -1:
        return index
    index = file_content.find('if __name__ == "__main__":')
    if index != -1:
        return index
    return file_content.find('if __name__ == \'__main__\':')


def index_end_driver_code(file_content: str) -> int:
    return file_content.find(str(DriverCode.END))


def len_end_driver_code() -> int:
    return len(str(DriverCode.END))
