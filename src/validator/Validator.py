import os

import openai

from src.generator.PromptGenerator import PromptGenerator


class Validator:

    def __init__(self, model):
        self.model = model

    def validate_all(self):
        prompt_fixes = PromptGenerator(['prompts/fixes_intro',
                                        'prompts/grammar',
                                        'prompts/fixes_instructions']).get_prompt()

        for problem in [f.path for f in os.scandir('problems') if f.is_dir()]:
            for program in [f.path for f in os.scandir(problem) if f.is_dir()]:
                prompt_repair = PromptGenerator(['prompts/repair_intro',
                                                 problem+'/description',
                                                 program+'/buggy.py',
                                                 'prompts/repair_instructions']).get_prompt()

                conversation = [{'role': 'user', 'content': prompt_repair}]

                answer = openai.ChatCompletion.create(
                    model=self.model,
                    messages=conversation,
                    temperature=0
                )
                fixed_program = answer['choices'][0]['message']['content']
                print(fixed_program)

                conversation.append({'role': 'assistant', 'content': fixed_program})
                conversation.append({'role': 'user', 'content': prompt_fixes})
                answer = openai.ChatCompletion.create(
                    model=self.model,
                    messages=conversation,
                    temperature=0
                )
                fixes = answer['choices'][0]['message']['content']
                print(fixes)
                