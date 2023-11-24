import ast
import os
import re
import time
from typing import List

import openai
from openai import ChatCompletion
from openai.error import RateLimitError, ServiceUnavailableError, Timeout, APIError

from src.generator.PromptGenerator import PromptGenerator
from src.llm.InvalidFixError import InvalidFixError
from src.utils.FileUtils import write_and_format, delete_file, get_result_file_content
from src.fixes.Fix import Fix


class LanguageModel:

    def __init__(self, model: str, incremental_prompting: bool, check_fixes: bool, max_attempts: int):
        self.__model = model
        self.prompt_fixes = PromptGenerator([os.path.join('prompts', 'fixes_intro'),
                                             os.path.join('prompts', 'grammar'),
                                             os.path.join('prompts', 'fixes_instructions')]).get_prompt()
        self.__incremental_prompting = incremental_prompting
        self.__check_fixes = check_fixes
        self.__max_grammar_attempts = max_attempts

    def __ask(self, conversation: List):
        waiting_time: int = 20
        while True:
            try:
                answer: ChatCompletion = openai.ChatCompletion.create(
                    model=self.__model,
                    messages=conversation,
                    temperature=0
                )
                break
            except (RateLimitError, ServiceUnavailableError, Timeout, APIError) as e:
                print(e)
                time.sleep(waiting_time)  # GPT-3.5 limit (for a free account): 3 requests / min; 200 requests / day
        return answer['choices'][0]['message']['content']

    @staticmethod
    def conversation_prompt_repair(problem: str, program_file: str) -> List:
        prompt_repair: str = PromptGenerator([os.path.join('prompts', 'repair_intro'),
                                              os.path.join(problem, 'description'),
                                              program_file,
                                              os.path.join('prompts', 'repair_instructions')]).get_prompt()

        return [{'role': 'user', 'content': prompt_repair}]

    def answer_fixed_program(self, problem: str, program_file: str) -> (str, List):
        conversation: List = self.conversation_prompt_repair(problem, program_file)
        gpt_fixed_program = self.__ask(conversation)

        program_path = os.path.dirname(program_file)
        tmp = os.path.join(program_path, 'tmp.py')
        write_and_format(tmp, ast.unparse(ast.parse(gpt_fixed_program)))
        solution = get_result_file_content(tmp)
        delete_file(tmp)
        return solution, conversation

    def answer_fixes(self, conversation: List, solution_class: str, counter: int = 0) -> List[Fix] | None:
        if counter == 0:  # how many times we already tried to get a valid fix
            conversation.append({'role': 'assistant', 'content': solution_class})
            conversation.append({'role': 'user', 'content': self.prompt_fixes})

        if counter == self.__max_grammar_attempts:
            return None

        gpt_fixes = self.__ask(conversation)

        if 'Line' not in gpt_fixes:
            print(gpt_fixes)
            return None

        # remove additional text (sometimes the LLM apologizes for making mistakes :) )
        gpt_fixes = gpt_fixes[gpt_fixes.index('Line'):]

        fixes = []
        gpt_fixes_lines = gpt_fixes.split('\n')
        program_lines = solution_class.split('\n')
        if len(gpt_fixes_lines) > len(program_lines):
            prompt_too_many_fixes = 'There are more fixes than program lines!' + \
                                    '\n Can you provide the correct list of fixes?'
            conversation.append({'role': 'user', 'content': prompt_too_many_fixes})
            return self.answer_fixes(conversation, solution_class, counter + 1)

        for gpt_fix in gpt_fixes_lines:
            matched = re.search(r"Line (\d+):(.*)", gpt_fix)
            if not matched:
                if self.__check_fixes:
                    raise InvalidFixError
                else:
                    lineno = -1  # default, to mark an error
                    text = gpt_fix
            else:
                lineno = int(matched.group(1))
                text = matched.group(2).lstrip()
            try:
                fix = Fix(lineno, text, check=self.__check_fixes)
                fixes.append(fix)
            except InvalidFixError as e:
                print('Invalid fix: ' + gpt_fix + ' ' + e.hint)
                prompt_incorrect_fix = 'The fix \"' + gpt_fix + '\" does not follow the grammar!\n' + e.hint + \
                                                                '\n Can you provide the correct list of fixes?'
                conversation.append({'role': 'user', 'content': prompt_incorrect_fix})
                return self.answer_fixes(conversation, solution_class, counter + 1)

        return fixes

    def answer(self, problem: str, program_file: str) -> (str, List[Fix] | None):
        solution_class, conversation = self.answer_fixed_program(problem, program_file)
        fixes = self.answer_fixes(conversation, solution_class)
        return solution_class, fixes
