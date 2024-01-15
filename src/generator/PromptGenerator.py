from pathlib import Path
from typing import List

from src.utils.DriverCode import DriverCode


class PromptGenerator:

    def __init__(self, paths: List[str]):
        self.prompt = ''
        for path in paths:
            if path.endswith('.py'):
                self.prompt += 'Buggy Program:\n'
                self.prompt += '```' + '\n'
                lines = Path(path).read_text().split('\n')
                for line in lines:
                    self.prompt += line + '\n'
                    if line.startswith(str(DriverCode.END)):
                        break  # do not include anything after the driver code (e.g., info about the mutation)
                self.prompt += '```' + '\n'
            else:
                self.prompt += Path(path).read_text()
            self.prompt += '\n\n'

    def get_prompt(self, to_replace: str = '', replacement: str = ''):
        if to_replace != '':
            self.prompt = self.prompt.replace(to_replace, replacement)
        return self.prompt
