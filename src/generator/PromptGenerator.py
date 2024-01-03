from pathlib import Path
from typing import List

from src.utils.DriverCode import DriverCode


class PromptGenerator:

    def __init__(self, paths: List[str]):
        self.prompt = ''
        for path in paths:
            file_content: str = Path(path).read_text()
            lines = file_content.split('\n')
            lines_without_comments = '\n'.join([line for line in lines if str(DriverCode.START) not in line and
                                                str(DriverCode.END) not in line])
            self.prompt += lines_without_comments + '\n\n'

    def get_prompt(self, to_replace: str = '', replacement: str = ''):
        if to_replace != '':
            self.prompt = self.prompt.replace(to_replace, replacement)
        return self.prompt
