import ast
import os
import re
import time
from typing import List
from ast import AST

import openai
from openai import ChatCompletion
from openai.error import RateLimitError, ServiceUnavailableError, Timeout

from src.generator.PromptGenerator import PromptGenerator
from src.utils.FileUtils import get_solution_class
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
                waiting_time += 20
        return answer['choices'][0]['message']['content']

    def answer_fixed_program(self, problem: str, program_file: str) -> (AST, List):
        prompt_repair: str = PromptGenerator([os.path.join('prompts', 'repair_intro'),
                                              os.path.join(problem, 'description'),
                                              program_file,
                                              os.path.join('prompts', 'repair_instructions')]).get_prompt()

        conversation: List = [{'role': 'user', 'content': prompt_repair}]
        gpt_fixed_program = self.__ask(conversation)

        fixed_program = os.linesep.join([s for s in gpt_fixed_program.splitlines() if s])  # remove empty lines
        program_ast = ast.parse(gpt_fixed_program)
        solution_class = get_solution_class(program_ast)
        return solution_class, conversation

    def answer_fixes(self, conversation: List, solution_class: AST) -> List[Fix]:
        conversation.append({'role': 'assistant', 'content': ast.unparse(solution_class)})
        conversation.append({'role': 'user', 'content': self.prompt_fixes})
        gpt_fixes = self.__ask(conversation)

        fixes = []
        for fix in gpt_fixes.split('\n'):
            matched = re.search(r"Line (\d+):(.*)", fix)
            lineno = int(matched.group(1))
            text = matched.group(2).lstrip()
            fixes.append(Fix(lineno, text))

        return fixes

    def answer(self, problem: str, program_file: str) -> (AST, List[Fix]):
        solution_class, conversation = self.answer_fixed_program(problem, program_file)
        fixes = self.answer_fixes(conversation, solution_class)
        return solution_class, fixes
