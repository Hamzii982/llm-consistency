import ast
import os
import re
import time
from typing import List
from ast import AST

import openai
from openai import ChatCompletion

from src.generator.PromptGenerator import PromptGenerator
from src.utils.FileUtils import get_solution_class
from src.validator.Fix import Fix


def ask_gpt(model: str, conversation: List):
    waiting_time: int = 20
    while True:
        try:
            answer: ChatCompletion = openai.ChatCompletion.create(
                model=model,
                messages=conversation,
                temperature=0
            )
            break
        except openai.error.RateLimitError:
            time.sleep(waiting_time)  # GPT-3.5 limit: 3 requests / min; 200 requests / day
            waiting_time += 20
    return answer['choices'][0]['message']['content']


def gpt_answer(model: str, problem: str, program_file: str, prompt_fixes: str) -> (AST, List[Fix]):
    prompt_repair: str = PromptGenerator([os.path.join('prompts', 'repair_intro'),
                                          os.path.join(problem, 'description'),
                                          program_file,
                                          os.path.join('prompts', 'repair_instructions')]).get_prompt()

    conversation = [{'role': 'user', 'content': prompt_repair}]
    gpt_fixed_program = ask_gpt(model, conversation)

    fixed_program = os.linesep.join([s for s in gpt_fixed_program.splitlines() if s])  # remove empty lines
    program_ast = ast.parse(fixed_program)
    solution_class = get_solution_class(program_ast)

    conversation.append({'role': 'assistant', 'content': ast.unparse(solution_class)})
    conversation.append({'role': 'user', 'content': prompt_fixes})
    gpt_fixes = ask_gpt(model, conversation)

    fixes = []
    for fix in gpt_fixes.split('\n'):
        matched = re.search(r"Line (\d+):(.*)", fix)
        lineno = int(matched.group(1))
        text = matched.group(2).lstrip()
        fixes.append(Fix(lineno, text))
    return solution_class, fixes
