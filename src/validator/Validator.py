import os

import openai

from src.generator.PromptGenerator import PromptGenerator


class Validator:

    def __init__(self, model):
        self.model = model

    def validate_all(self):
        for problem in [f.path for f in os.scandir('problems') if f.is_dir()]:
            for program in [f.path for f in os.scandir(problem) if f.is_dir()]:
                prompt_repair = PromptGenerator(['prompts/repair_intro',
                                                 problem+'/description',
                                                 program+'/buggy.py',
                                                 'prompts/repair_instructions']).get_prompt()
                answer = openai.ChatCompletion.create(
                    model=self.model,
                    messages=[
                        {'role': 'user',
                         'content': prompt_repair}
                    ],
                    temperature=0
                )
                fixed_program = answer['choices'][0]['message']['content']
                print(fixed_program)
