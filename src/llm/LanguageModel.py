import ast
import os
import re
import time
from typing import List

import openai
from openai import ChatCompletion
from openai.error import RateLimitError, ServiceUnavailableError, Timeout

from src.generator.PromptGenerator import PromptGenerator
from src.llm.InvalidFixError import InvalidFixError
from src.utils.FileUtils import get_solution_class, get_fixes, as_string
from src.utils.GrammarUtils import matches_grammar
from src.validator.Fix import Fix


class LanguageModel:

    def __init__(self, model):
        self.model = model
        self.prompt_fixes = PromptGenerator([os.path.join('prompts', 'fixes_intro'),
                                             os.path.join('prompts', 'grammar'),
                                             os.path.join('prompts', 'fixes_instructions')]).get_prompt()

    def __ask(self, conversation: List):
        waiting_time: int = 20
        while True:
            try:
                answer: ChatCompletion = openai.ChatCompletion.create(
                    model=self.model,
                    messages=conversation,
                    temperature=0
                )
                break
            except (RateLimitError, ServiceUnavailableError, Timeout):
                time.sleep(waiting_time)  # GPT-3.5 limit: 3 requests / min; 200 requests / day
        return answer['choices'][0]['message']['content']

    def answer_fixed_program(self, problem: str, program_file: str) -> (str, List):
        prompt_repair: str = PromptGenerator([os.path.join('prompts', 'repair_intro'),
                                              os.path.join(problem, 'description'),
                                              program_file,
                                              os.path.join('prompts', 'repair_instructions')]).get_prompt()

        conversation: List = [{'role': 'user', 'content': prompt_repair}]
        gpt_fixed_program = self.__ask(conversation)

        program_ast = ast.parse(gpt_fixed_program)
        solution_class = get_solution_class(program_ast)
        return ast.unparse(solution_class), conversation

    def answer_fixes(self, conversation: List, solution_class: str) -> List[Fix]:
        conversation.append({'role': 'assistant', 'content': solution_class})
        conversation.append({'role': 'user', 'content': self.prompt_fixes})
        gpt_fixes = self.__ask(conversation)

        fixes = []
        for fix in gpt_fixes.split('\n'):
            matched = re.search(r"Line (\d+):(.*)", fix)
            if not matched:
                raise InvalidFixError
            lineno = int(matched.group(1))
            text = matched.group(2).lstrip()
            if matches_grammar(text):
                fixes.append(Fix(lineno, text))
            else:
                print('The fix ' + fix + ' does not respect the grammar')

        return fixes

    def answer(self, problem: str, program_file: str) -> (str, List[Fix]):
        solution_class, conversation = self.answer_fixed_program(problem, program_file)
        fixes = self.answer_fixes(conversation, solution_class)
        return solution_class, fixes

    def cache_results(self, program_path: str, program: str, fixes: List[Fix]):
        self.cache_program(program_path, program)
        self.cache_fixes(program_path, fixes)

    def cache_program(self, program_path: str, program: str):
        fixed_program_path = self.get_fixed_program_path(program_path)
        with open(fixed_program_path, 'w') as cached_program:
            cached_program.write(program)
        os.system('black -q ' + fixed_program_path)  # format the cached file

    def cache_fixes(self, program_path: str, fixes: List[Fix]):
        with open(self.get_fixes_path(program_path), 'w') as cached_fixes:
            cached_fixes.write(as_string(fixes))

    def get_cached_program(self, program_path: str) -> str | None:
        fixed_program_path = self.get_fixed_program_path(program_path)
        if os.path.isfile(fixed_program_path):
            with open(fixed_program_path, 'r') as cached_program:
                fixed_program = ast.parse(cached_program.read())
                return ast.unparse(get_solution_class(fixed_program))
        return None

    def get_cached_fixes(self, program_path: str) -> List[Fix] | None:
        fixes_path = self.get_fixes_path(program_path)
        if os.path.isfile(fixes_path):
            with open(fixes_path, 'r') as cached_fixes:
                return get_fixes(cached_fixes.read())
        return None

    def get_cached_results(self, program_path: str) -> (str | None, List[Fix] | None):
        fixed_solution_class = self.get_cached_program(program_path)
        fixes = self.get_cached_fixes(program_path)
        return fixed_solution_class, fixes

    def get_fixed_program_path(self, program_path: str) -> str:
        return os.path.join(program_path, self.model + '_' + 'fixed.py')

    def get_fixes_path(self, program_path: str) -> str:
        return os.path.join(program_path, self.model + '_' + 'fixes.txt')
