from pathlib import Path
from typing import List


class PromptGenerator:

    def __init__(self, paths: List[str]):
        self.prompt = ''
        for path in paths:
            self.prompt += Path(path).read_text() + '\n\n'

    def get_prompt(self):
        return self.prompt
