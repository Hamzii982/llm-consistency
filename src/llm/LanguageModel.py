import ast
import os
import re
import time
from pathlib import Path
from typing import List

import openai
from openai import ChatCompletion
from openai.error import RateLimitError, ServiceUnavailableError, Timeout, APIError

from src.checker.CorrectnessResult import CorrectnessResult
from src.checker.CorrectnessStatus import CorrectnessStatus
from src.fixes.FixesFactory import FixesFactory
from src.fixes.executable.ExecutableFix import ExecutableFix
from src.fixes.executable.Program import Program
from src.generator.PromptGenerator import PromptGenerator
from src.fixes.InvalidFixError import InvalidFixError
from src.utils.FileUtils import write_and_format, delete_file, get_result_file_content, index_start_driver_code
from src.fixes.Fix import Fix
from src.checker.ProgramCorrectnessChecker import ProgramCorrectnessChecker


class LanguageModel:

    def __init__(self, model: str, independent_queries: bool, incremental_prompting: bool, check_fixed_program: bool,
                 check_fixes: bool, max_attempts: int, checker: ProgramCorrectnessChecker):
        self.__model = model
        self.prompt_fixes = PromptGenerator([os.path.join('prompts', 'fixes_intro'),
                                             os.path.join('prompts', 'grammar'),
                                             os.path.join('prompts', 'fixes_instructions')]).get_prompt()
        self.prompt_grammar = PromptGenerator([os.path.join('prompts', 'grammar')]).get_prompt()
        self.__independent_queries = independent_queries
        self.__incremental_prompting = incremental_prompting
        self.__check_fixed_program = check_fixed_program
        self.__check_fixes = check_fixes
        self.__max_attempts = max_attempts
        self.__checker = checker
        self.__factory = FixesFactory()

    def __ask(self, conversation: List):
        waiting_time: int = 20
        while True:
            try:
                if not self.__independent_queries:
                    answer: ChatCompletion = openai.ChatCompletion.create(
                        model=self.__model,
                        messages=conversation,
                        temperature=0
                    )
                else:
                    answer: ChatCompletion = openai.ChatCompletion.create(
                        model=self.__model,
                        messages=conversation
                    )
                break
            except (RateLimitError, ServiceUnavailableError, Timeout, APIError) as e:
                print(e)
                time.sleep(waiting_time)
        return answer['choices'][0]['message']['content']

    def conversation_prompt_repair(self, problem_path: str, buggy_program_path: str, changes: int = 0) -> List:
        if not self.__incremental_prompting:
            repair_prompt_generator = PromptGenerator([os.path.join('prompts', 'repair_intro'),
                                                       os.path.join(problem_path, 'description'),
                                                       buggy_program_path,
                                                       os.path.join('prompts', 'repair_instructions')])
            prompt_repair: str = repair_prompt_generator.get_prompt()
        else:
            repair_prompt_generator = PromptGenerator([os.path.join('prompts', 'repair_intro'),
                                                       os.path.join(problem_path, 'description'),
                                                       buggy_program_path,
                                                       os.path.join('prompts', 'incremental_repair_instructions')])
            prompt_repair: str = repair_prompt_generator.get_prompt('<x>', str(changes))

        return [{'role': 'system', 'content': 'You are a helpful assistant.'},
                {'role': 'user', 'content': prompt_repair}]

    def answer_fixed_program(self, program_path: str, problem_path: str, buggy_program_path: str, conversation: List,
                             test_driver: str, counter: int = 1) -> str:
        gpt_fixed_program: str = self.__ask(conversation)

        if self.__incremental_prompting:
            if gpt_fixed_program == 'Impossible':
                if counter < self.__max_attempts:
                    counter = counter + 1
                    conversation.append({'role': 'assistant', 'content': gpt_fixed_program})
                    prompt = PromptGenerator([os.path.join('prompts',
                                             'incremental_repair_instructions')]).get_prompt('<x>', str(counter))
                    conversation.append({'role': 'user', 'content': prompt})
                    return self.answer_fixed_program(program_path, problem_path, buggy_program_path, conversation,
                                                     test_driver, counter)
                else:
                    return gpt_fixed_program

        # remove additional text (before and after the solution)
        matched = re.search(r"from [a-zA-Z]+ import", gpt_fixed_program)
        if matched:
            index = matched.start()
            gpt_fixed_program = gpt_fixed_program[index:]
        else:
            gpt_fixed_program = gpt_fixed_program[gpt_fixed_program.index('class Solution:'):]
        start_index = index_start_driver_code(gpt_fixed_program)
        if start_index != -1:
            gpt_fixed_program = gpt_fixed_program[:start_index]  # remove the driver code and everything after it
        gpt_fixed_program = gpt_fixed_program.replace('```', '')

        program = ast.unparse(ast.parse(gpt_fixed_program))
        program += '\n\n\n' + test_driver  # (re)insert the driver code (the parser removes the comments)

        tmp = os.path.join(program_path, 'tmp.py')
        write_and_format(tmp, program)
        fixed_program = get_result_file_content(tmp)

        if self.__check_fixed_program:
            validation_test_cases, test_testcases = self.__checker.program_to_testcases[program_path]
            result: CorrectnessResult = self.__checker.validate_file(tmp, validation_test_cases)
            if result.status is CorrectnessStatus.INCORRECT and counter < self.__max_attempts:
                delete_file(tmp)
                conversation.append({'role': 'assistant', 'content': fixed_program})
                print('Incorrect program: \n' + fixed_program + '\nexpected output: ' + result.expected_output +
                      '\nactual output: ' + result.actual_output + '\nexplanation: ' + result.explanation)
                prompt_incorrect_program = 'The program you provided above is incorrect!\n'
                if result.explanation == '':
                    prompt_incorrect_program += 'For the inputs\n' + result.test_inputs + \
                                                '\nthe expected output is ' + result.expected_output + \
                                                ' but your program outputs ' + result.actual_output
                elif result.explanation == 'timeout':
                    prompt_incorrect_program += 'For the inputs\n' + result.test_inputs + '\nyour program does not ' \
                                                                                          'terminate within 2s'
                else:
                    prompt_incorrect_program += result.explanation
                prompt_incorrect_program += '\nCan you provide the correct fixed program? ' \
                                            'Do not comment, do not explain.'
                conversation.append({'role': 'user', 'content': prompt_incorrect_program})
                return self.answer_fixed_program(program_path, problem_path, buggy_program_path, conversation,
                                                 test_driver, counter + 1)
        elif self.__independent_queries and counter < self.__max_attempts:
            validation_test_cases, test_testcases = self.__checker.program_to_testcases[program_path]
            result: CorrectnessResult = self.__checker.validate_file(tmp, validation_test_cases)
            prompt_result: str = str(result.status) + ' program'
            conversation.append({'role': 'user', 'content': prompt_result})
            repair_prompt_generator = PromptGenerator([os.path.join('prompts', 'repair_intro'),
                                                       os.path.join(problem_path, 'description'),
                                                       buggy_program_path,
                                                       os.path.join('prompts', 'repair_instructions')])
            prompt_repair: str = repair_prompt_generator.get_prompt('I’m working on a Python',
                                                                    'I’m working on a new Python')
            conversation.append({'role': 'user', 'content': prompt_repair})
            return self.answer_fixed_program(program_path, problem_path, buggy_program_path, conversation,
                                             test_driver, counter + 1)

        delete_file(tmp)
        return fixed_program

    def __invalid_fix(self, conversation: List, buggy_program: str, fixed_program: str, counter: int, gpt_fix: str,
                      gpt_fixes, prompt_incorrect_fix: str, e: InvalidFixError = None) -> List[Fix] | None:
        print('Invalid fix: ' + gpt_fix + ' ' + e.hint if e is not None else '')
        conversation.append({'role': 'assistant', 'content': gpt_fixes})
        conversation.append({'role': 'user', 'content': prompt_incorrect_fix})
        return self.answer_fixes(conversation, buggy_program, fixed_program, counter + 1)

    def answer_fixes(self, conversation: List, buggy_program: str, fixed_program: str, counter: int = 0) -> \
            List[Fix] | None:
        if counter == 0:  # how many times we already tried to get a valid fix
            conversation.append({'role': 'assistant', 'content': fixed_program})
            conversation.append({'role': 'user', 'content': self.prompt_fixes})

        fixes = []

        if counter == self.__max_attempts:
            return fixes

        gpt_fixes = self.__ask(conversation)

        if 'Line' not in gpt_fixes:
            print(gpt_fixes)
            return None

        # remove additional text (sometimes the LLM apologizes for making mistakes :) )
        gpt_fixes = gpt_fixes[gpt_fixes.index('Line'):]

        gpt_fixes_lines = gpt_fixes.split('\n')

        for gpt_fix in gpt_fixes_lines:
            matched = re.search(r"Line (\d+):(.*)", gpt_fix)
            if not matched:
                if self.__check_fixes:
                    prompt_incorrect_fix = 'The fix ' + gpt_fix + ' does not follow the expected format: ' \
                                           '"Line" <program line number>":" <fix>' + \
                                           '\nOther fixes may also be incorrect, I only listed the first one.\n' \
                                           'Can you provide the correct list of fixes according to this format? ' \
                                           'Do not comment, do not explain.'
                    return self.__invalid_fix(conversation, buggy_program, fixed_program, counter + 1, gpt_fix,
                                              gpt_fixes, prompt_incorrect_fix)
                else:
                    lineno = -1  # default, to mark an error
                    text = gpt_fix
            else:
                lineno = int(matched.group(1))
                text = matched.group(2).lstrip()
            try:
                fix: Fix = self.__factory.create(lineno, text, check=self.__check_fixes)
                if self.__check_fixes and isinstance(fix, ExecutableFix):
                    try:
                        fix.apply_to_program(Program(buggy_program))
                    except InvalidFixError as e:
                        prompt_incorrect_fix = 'The fix ' + gpt_fix + ' is incorrect:' + e.hint + \
                                               '\nOther fixes may also be incorrect, I only listed the first one.\n' \
                                               'Can you provide the minimal list of fixes according to the grammar:' \
                                               '\n' + self.prompt_grammar + 'Do not comment, do not explain.'
                        return self.__invalid_fix(conversation, buggy_program, fixed_program, counter + 1, gpt_fix,
                                                  gpt_fixes, prompt_incorrect_fix, e)
                fixes.append(fix)
            except InvalidFixError as e:
                prompt_incorrect_fix = 'The fix ' + gpt_fix + ' does not follow the expected grammar:\n' + e.hint + \
                                       '\nOther fixes may also be incorrect, I only listed the first one.\n' \
                                       'Can you provide the minimal list of fixes according to the grammar:\n' + \
                                       self.prompt_grammar + 'Do not comment, do not explain.'
                return self.__invalid_fix(conversation, buggy_program, fixed_program, counter + 1, gpt_fix,
                                          gpt_fixes, prompt_incorrect_fix, e)

        return fixes

    def answer(self, program_path: str, problem_path: str, buggy_program_path: str, test_driver: str,
               changes: int = 1) -> (str, List[Fix]):
        conversation: List = self.conversation_prompt_repair(problem_path, buggy_program_path, changes)
        fixed_program = self.answer_fixed_program(program_path, problem_path, buggy_program_path, conversation,
                                                  test_driver, changes)
        buggy_program: str = Path(buggy_program_path).read_text()
        fixes = self.answer_fixes(conversation, buggy_program, fixed_program)
        return fixed_program, fixes
