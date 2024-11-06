import ast
import os
import re
import time
from typing import List

import openai
from openai import ChatCompletion
from openai.error import RateLimitError, ServiceUnavailableError, Timeout, APIError

from src.checker.CorrectnessResult import CorrectnessResult
from src.checker.CorrectnessStatus import CorrectnessStatus
from src.checker.FixesCorrectnessChecker import FixesCorrectnessChecker
from src.checker.ProgramCorrectnessChecker import ProgramCorrectnessChecker
from src.fixes.FixesFactory import FixesFactory
from src.fixes.executable.Program import Program
from src.generator.PromptGenerator import PromptGenerator
from src.fixes.InvalidFixError import InvalidFixError
from src.utils.FileUtils import write_and_format, delete_file, get_file_content, index_start_driver_code, \
    format_fixes
from src.fixes.Fix import Fix
from src.utils.RunnerUtils import get_list_of_fixes, as_string, as_comment


class LanguageModel:

    def __init__(self, model: str, independent_queries: bool, incremental_prompting: bool, check_fixed_program: bool,
                 check_fixes: bool, max_attempts: int, program_checker: ProgramCorrectnessChecker,
                 fixes_checker: FixesCorrectnessChecker):
        self.__model = model
        self.prompt_fixes = PromptGenerator([os.path.join('prompts', 'fixes_intro'),
                                             os.path.join('prompts', 'grammar_output'),
                                             os.path.join('prompts', 'grammar_fixes'),
                                             os.path.join('prompts', 'fixes_instructions')]).get_prompt()
        self.prompt_grammar = PromptGenerator([os.path.join('prompts', 'grammar_output'),
                                               os.path.join('prompts', 'grammar_fixes')]).get_prompt()
        self.__independent_queries = independent_queries
        self.__incremental_prompting = incremental_prompting
        self.__check_fixed_program = check_fixed_program
        self.__check_fixes = check_fixes
        self.__max_attempts = max_attempts
        self.__fixes_checker = fixes_checker
        self.__program_checker = program_checker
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

    @staticmethod
    def __repeat_incremental_prompt(line_counter: int) -> str:
        return '\nCan you provide the correct fixed program by changing exactly ' + str(line_counter) + \
               'line(s) of code? ?\n If this is not possible, answer \'Impossible\'. Do not comment, do not explain.'

    @staticmethod
    def __repeat_prompt() -> str:
        return '\nCan you provide the correct fixed program? Do not comment, do not explain.'

    def __incorrect_program(self, program_path: str, problem_path: str, buggy_program_path: str, conversation: List,
                            prompt_incorrect_program: str, test_driver: str, program_length: int,
                            fixed_program: str, counter: int, line_counter: int) -> str:
        conversation.append({'role': 'assistant', 'content': fixed_program})
        conversation.append({'role': 'user', 'content': prompt_incorrect_program})
        return self.answer_fixed_program(program_path, problem_path, buggy_program_path, conversation,
                                         test_driver, program_length, previous_answer=fixed_program,
                                         counter=counter + 1, line_counter=line_counter)

    def answer_fixed_program(self, program_path: str, problem_path: str, buggy_program_path: str, conversation: List,
                             test_driver: str, program_length: int, fixed_program: str = '', previous_answer: str = '',
                             counter: int = 1, line_counter: int = 1) -> str:

        if fixed_program == '':
            gpt_fixed_program: str = self.__ask(conversation)
        else:
            gpt_fixed_program: str = fixed_program  # we already have a fixed program from the base settings

        if gpt_fixed_program == previous_answer:  # the model returned again the same wrong answer
            if self.__incremental_prompting and 'Impossible' in gpt_fixed_program:
                return as_comment(gpt_fixed_program)
            return gpt_fixed_program

        if self.__incremental_prompting:
            if 'Impossible' in gpt_fixed_program:
                if line_counter < program_length:
                    line_counter = line_counter + 1
                    conversation.append({'role': 'assistant', 'content': gpt_fixed_program})
                    prompt = PromptGenerator([os.path.join('prompts', 'incremental_repair_instructions')]). \
                        get_prompt('<x>', str(line_counter))
                    conversation.append({'role': 'user', 'content': prompt})
                    return self.answer_fixed_program(program_path, problem_path, buggy_program_path, conversation,
                                                     test_driver, program_length, previous_answer=gpt_fixed_program,
                                                     counter=1, line_counter=line_counter)
                else:
                    return as_comment(gpt_fixed_program)

        # remove additional text (before and after the solution)
        matched = re.search(r"from [a-zA-Z]+ import", gpt_fixed_program)
        if matched:
            index = matched.start()
            gpt_fixed_program = gpt_fixed_program[index:]
        elif 'class Solution:' in gpt_fixed_program:
            gpt_fixed_program = gpt_fixed_program[gpt_fixed_program.index('class Solution:'):]
        elif self.__incremental_prompting and self.__check_fixed_program and counter < self.__max_attempts:
            gpt_fixed_program = gpt_fixed_program.replace('```', '').replace('python\n', '')
            prompt_incorrect_program = 'The previous answer you provided does not contain class Solution!\n'
            prompt_incorrect_program += self.__repeat_incremental_prompt(line_counter)
            return self.__incorrect_program(program_path, problem_path, buggy_program_path, conversation,
                                            prompt_incorrect_program, test_driver, program_length, gpt_fixed_program,
                                            counter + 1, line_counter)
        start_index = index_start_driver_code(gpt_fixed_program)
        if start_index != -1:
            gpt_fixed_program = gpt_fixed_program[:start_index]  # remove the driver code and everything after it
        gpt_fixed_program = gpt_fixed_program.replace('```', '').replace('python\n', '')

        if self.__incremental_prompting and 'Impossible' in gpt_fixed_program:
            program = as_comment(gpt_fixed_program)
        else:
            try:
                program = ast.unparse(ast.parse(gpt_fixed_program))
            except IndentationError as e:
                if self.__check_fixed_program and counter < self.__max_attempts:
                    prompt_incorrect_program = 'The program you provided above is syntactically incorrect: ' + \
                                               e.text + '!\n'
                    if self.__incremental_prompting:
                        prompt_incorrect_program += self.__repeat_incremental_prompt(line_counter)
                    else:
                        prompt_incorrect_program += self.__repeat_prompt()
                    return self.__incorrect_program(program_path, problem_path, buggy_program_path, conversation,
                                                    prompt_incorrect_program, test_driver, program_length,
                                                    gpt_fixed_program, counter + 1, line_counter)
                else:
                    program = gpt_fixed_program

            program += '\n\n\n' + test_driver  # (re)insert the driver code (the parser removes the comments)

        tmp = os.path.join(program_path, 'tmp.py')
        write_and_format(tmp, program)
        fixed_program = get_file_content(tmp)

        if self.__check_fixed_program:
            validation_test_cases, test_testcases = self.__program_checker.program_to_testcases[program_path]
            result: CorrectnessResult = self.__program_checker.validate_file(tmp, validation_test_cases)
            if result.status is CorrectnessStatus.INCORRECT and counter < self.__max_attempts:
                delete_file(tmp)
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
                if self.__incremental_prompting:
                    prompt_incorrect_program += self.__repeat_incremental_prompt(line_counter)
                else:
                    prompt_incorrect_program += self.__repeat_prompt()
                return self.__incorrect_program(program_path, problem_path, buggy_program_path, conversation,
                                                prompt_incorrect_program, test_driver, program_length, fixed_program,
                                                counter + 1, line_counter)
        elif self.__independent_queries and counter < self.__max_attempts:
            validation_test_cases, test_testcases = self.__program_checker.program_to_testcases[program_path]
            result: CorrectnessResult = self.__program_checker.validate_file(tmp, validation_test_cases)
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
                                             test_driver, program_length, previous_answer=gpt_fixed_program,
                                             counter=counter + 1, line_counter=line_counter)

        delete_file(tmp)
        return fixed_program

    def __invalid_fix(self, conversation: List, buggy_program_path: str, fixed_program: str, counter: int,
                      gpt_fixes: str, prompt_incorrect_fixes: str) -> List[Fix]:
        conversation.append({'role': 'assistant', 'content': gpt_fixes})
        conversation.append({'role': 'user', 'content': prompt_incorrect_fixes})
        return self.answer_fixes(conversation, buggy_program_path, fixed_program, previous_answer=gpt_fixes,
                                 counter=counter + 1)

    @staticmethod
    def __wrong_fixes(previous_fixes: str = '') -> List[Fix]:
        fixes, _ = get_list_of_fixes(previous_fixes, check=False)
        return fixes

    def answer_fixes(self, conversation: List, buggy_program_path: str, fixed_program: str, cached_fixes: str = '',
                     previous_answer: str = '', counter: int = 0) -> List[Fix]:

        if self.__incremental_prompting and 'Impossible' in fixed_program:
            return []

        python_fixed_program: str = 'Fixed Program:\n' + '```' + '\n' + fixed_program + '```' + '\n'

        if counter == 0:  # how many times we already tried to get a valid fix
            conversation.append({'role': 'assistant', 'content': python_fixed_program})
            conversation.append({'role': 'user', 'content': self.prompt_fixes})

        if counter == self.__max_attempts:
            return self.__wrong_fixes(previous_answer)

        if cached_fixes != '':
            gpt_fixes: str = cached_fixes
        else:
            gpt_fixes: str = self.__ask(conversation)

        if 'Line' not in gpt_fixes:
            print(gpt_fixes)
            return self.__wrong_fixes(gpt_fixes)

        if gpt_fixes == previous_answer:  # the model returned again the same wrong answer
            return self.__wrong_fixes(gpt_fixes)

        # remove additional text (sometimes the LLM apologizes for making mistakes :) )
        gpt_fixes = gpt_fixes[gpt_fixes.index('Line'):]

        gpt_fixes_lines = format_fixes(gpt_fixes)

        prompt_incorrect_fixes = ''
        buggy_program: str = get_file_content(buggy_program_path, remove_final_comments=True)
        original_program: Program = Program(buggy_program)
        lines = original_program.length()

        if self.__check_fixes and len(gpt_fixes_lines) > lines:
            prompt_incorrect_fixes += 'There are more modifications than program lines: the Buggy Program has only ' + \
                                      str(lines) + ' lines\n'
            prompt_incorrect_fixes += 'Can you provide the minimal list of differences between the Buggy Program and ' \
                                      'the Fixed Program according to the grammar:\n' + self.prompt_grammar + \
                                      'Pay attention at the line numbers. Do not comment, do not explain.'
            return self.__invalid_fix(conversation, buggy_program_path, fixed_program, counter,
                                      '\n'.join(gpt_fixes_lines[:lines + 1]), prompt_incorrect_fixes)

        fixes = []
        for gpt_fix in gpt_fixes_lines:
            matched = re.search(r"Line (\d+):(.*)", gpt_fix)
            if not matched:
                if self.__check_fixes:
                    prompt_incorrect_fixes += 'The output ' + gpt_fix + ' does not follow the expected format: ' \
                                              '"Line" <Buggy Program line number>":" <fix> "because" <explanation> \n'
                    continue
                else:
                    lineno = -1  # default, to mark an error
                    text = gpt_fix
            else:
                lineno = int(matched.group(1))
                text = matched.group(2).lstrip()
            try:
                fix: Fix = self.__factory.create(lineno, text, check=self.__check_fixes)
                fixes.append(fix)
            except InvalidFixError as e:
                if self.__check_fixes:
                    prompt_incorrect_fixes += 'The fix ' + gpt_fix + ' does not follow the expected grammar: ' + \
                                              e.hint + '\n'

        if prompt_incorrect_fixes == '' and self.__check_fixes and counter < self.__max_attempts:
            result: CorrectnessResult = self.__fixes_checker.validate_fixes_against_program(fixes, buggy_program_path,
                                                                                            fixed_program)
            if result.status is CorrectnessStatus.INCORRECT:
                if result.explanation != '':
                    prompt_incorrect_fixes += result.explanation
                else:
                    prompt_incorrect_fixes += 'Applying the changes: \n' + gpt_fixes + '\n to the Buggy Program does ' \
                                              'not lead to the Fixed Program, but to \n' + result.actual_output + '\n'

        if self.__check_fixes and prompt_incorrect_fixes != '' and counter < self.__max_attempts:
            prompt_incorrect_fixes += 'Can you provide the minimal list of differences between the Buggy Program and ' \
                                      'the Fixed Program according to the grammar:\n' + self.prompt_grammar + \
                                      'Pay attention at the line numbers. Do not comment, do not explain.'
            return self.__invalid_fix(conversation, buggy_program_path, fixed_program, counter,
                                      '\n'.join(line for line in gpt_fixes_lines), prompt_incorrect_fixes)

        return fixes

    def answer(self, program_path: str, problem_path: str, buggy_program_path: str, test_driver: str,
               fixed_program=None, check_given_program: bool = False, fixes: List[Fix] = None,
               check_given_fixes: bool = False, attempts: int = 1) -> (str, List[Fix]):
        conversation: List = self.conversation_prompt_repair(problem_path, buggy_program_path, attempts)

        buggy_program = get_file_content(buggy_program_path, remove_final_comments=True)
        buggy_solution = buggy_program.replace(test_driver, '')
        program_length = len([line for line in buggy_solution.split('\n') if line])

        if fixed_program is None:
            fixed_program = self.answer_fixed_program(program_path, problem_path, buggy_program_path, conversation,
                                                      test_driver, program_length, previous_answer='', counter=attempts)
        elif check_given_program and self.__check_fixed_program and \
                (not self.__incremental_prompting or 'Impossible' not in fixed_program):
            fixed_program = self.answer_fixed_program(program_path, problem_path, buggy_program_path, conversation,
                                                      test_driver, program_length, fixed_program=fixed_program,
                                                      previous_answer='', counter=attempts)

        if fixes is None:
            fixes = self.answer_fixes(conversation, buggy_program_path, fixed_program)
        elif check_given_fixes and self.__check_fixes:
            cached_fixes: str = as_string(fixes).replace('Line -1:', '')
            fixes = self.answer_fixes(conversation, buggy_program_path, fixed_program, cached_fixes=cached_fixes)

        return fixed_program, fixes
