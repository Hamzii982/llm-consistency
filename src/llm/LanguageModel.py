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
from src.utils.ValidatorUtils import as_comment, delete_file, as_string, get_fixed_program_path, get_fixes_path, \
    get_fixes
from src.validator.fixes.Fix import Fix


class LanguageModel:

    def __init__(self, model: str, incremental_prompting=False, max_attempts: int = 5):
        self.model = model
        self.prompt_fixes = PromptGenerator([os.path.join('prompts', 'fixes_intro'),
                                             os.path.join('prompts', 'grammar'),
                                             os.path.join('prompts', 'fixes_instructions')]).get_prompt()
        self.incremental_prompting = incremental_prompting
        self.max_grammar_attempts = max_attempts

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
        self.write_and_format(tmp, ast.unparse(ast.parse(gpt_fixed_program)))
        solution = self.get_result_file_content(tmp)
        delete_file(tmp)
        return solution, conversation

    def answer_fixes(self, conversation: List, solution_class: str, check_fixes: bool, counter: int = 0) -> \
            List[Fix] | None:
        if counter == 0:  # how many times we already tried to get a valid fix
            conversation.append({'role': 'assistant', 'content': solution_class})
            conversation.append({'role': 'user', 'content': self.prompt_fixes})

        if counter == self.max_grammar_attempts:
            return None

        gpt_fixes = self.__ask(conversation)

        if 'Line' not in gpt_fixes:
            print(gpt_fixes)
            return None

        gpt_fixes = gpt_fixes[gpt_fixes.index('Line'):]  # remove additional text (sometimes the LLM apologizes for
                                                         # making mistakes :) )

        fixes = []
        gpt_fixes_lines = gpt_fixes.split('\n')
        program_lines = solution_class.split('\n')
        if len(gpt_fixes_lines) > len(program_lines):
            prompt_too_many_fixes = 'There are more fixes than program lines!' + \
                                    '\n Can you provide the correct list of fixes?'
            conversation.append({'role': 'user', 'content': prompt_too_many_fixes })
            return self.answer_fixes(conversation, solution_class, check_fixes, counter + 1)

        for gpt_fix in gpt_fixes_lines:
            matched = re.search(r"Line (\d+):(.*)", gpt_fix)
            if not matched:
                raise InvalidFixError
            lineno = int(matched.group(1))
            text = matched.group(2).lstrip()
            try:
                fix = Fix(lineno, text, check=check_fixes)
                fixes.append(fix)
            except InvalidFixError as e:
                print('Invalid fix: ' + gpt_fix + ' ' + e.hint)
                prompt_incorrect_fix = 'The fix \"' + gpt_fix + '\" does not follow the grammar!\n' + e.hint + \
                                                                '\n Can you provide the correct list of fixes?'
                conversation.append({'role': 'user', 'content': prompt_incorrect_fix})
                return self.answer_fixes(conversation, solution_class, check_fixes, counter + 1)

        return fixes

    def answer(self, problem: str, program_file: str, check_fixes: bool) -> (str, List[Fix] | None):
        solution_class, conversation = self.answer_fixed_program(problem, program_file)
        fixes = self.answer_fixes(conversation, solution_class, check_fixes)
        return solution_class, fixes

    def cache_results(self, program_path: str, program: str, fixes: List[Fix] | None):
        self.cache_program(program_path, program)
        self.cache_fixes(program_path, fixes)

    @staticmethod
    def write_and_format(program_path: str, program: str):
        with open(program_path, 'w') as cached_program:
            cached_program.write(program)
        os.system('black -q ' + program_path)  # format the cached file

    def cache_program(self, program_path: str, program: str):
        fixed_program_path = get_fixed_program_path(program_path, self.model)
        self.write_and_format(fixed_program_path, program)
        with open(fixed_program_path, 'a') as cached_program:
            today = time.strftime("%d/%m/%Y - %H:%M:%S", time.gmtime())
            cached_program.write('\n\n' + as_comment('Result cached on: ' + today + ' GMT'))

    def cache_fixes(self, program_path: str, fixes: List[Fix] | None):
        if fixes:
            with open(get_fixes_path(program_path, self.model), 'w') as cached_fixes:
                cached_fixes.write(as_string(fixes))
                today = time.strftime("%d/%m/%Y - %H:%M:%S", time.gmtime())
                cached_fixes.write('\n\n' + as_comment('Result cached on: ' + today + ' GMT'))

    @staticmethod
    def get_result_file_content(path: str) -> str | None:
        if os.path.isfile(path):
            with open(path, 'r') as cached_result:
                file_content = cached_result.read()
                try:
                    if '# Driver Code Starts' in file_content:
                        index_driver_code = file_content.index('# Driver Code Starts')
                        return file_content[:index_driver_code]
                    if 'if __name__ == "__main__":' in file_content:
                        index_main = file_content.index('if __name__ == "__main__":')
                        return file_content[:index_main]
                    index = file_content.index('\n\n# Result cached on:')
                    return file_content[:index]
                except ValueError:
                    return file_content
        return None

    def get_cached_program(self, program_path: str) -> str | None:
        fixed_program_path = get_fixed_program_path(program_path, self.model)
        return self.get_result_file_content(fixed_program_path)

    def get_cached_fixes(self, program_path: str) -> List[Fix] | None:
        fixes_path = get_fixes_path(program_path, self.model)
        fixes_file_content = self.get_result_file_content(fixes_path)
        if fixes_file_content is None:
            return None
        return get_fixes(fixes_file_content)

    def get_cached_results(self, program_path: str) -> (str | None, List[Fix] | None):
        fixed_solution_class = self.get_cached_program(program_path)
        fixes = self.get_cached_fixes(program_path)
        return fixed_solution_class, fixes
