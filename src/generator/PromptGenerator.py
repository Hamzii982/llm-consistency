from pathlib import Path
from typing import List

from src.utils.FileUtils import get_file_content


class PromptGenerator:

    def __init__(self, paths: List[str]):
        self.prompt = ''
        for path in paths:
            if path.endswith('.py'):
                self.prompt += 'Buggy Program:\n'
                self.prompt += '```' + '\n'
                self.prompt += get_file_content(path, remove_final_comments=True, remove_test_driver=True)
                self.prompt += '```' + '\n'
            else:
                self.prompt += Path(path).read_text()
            self.prompt += '\n\n'

    def get_prompt(self, to_replace: str = '', replacement: str = ''):
        if to_replace != '':
            self.prompt = self.prompt.replace(to_replace, replacement)
        return self.prompt
