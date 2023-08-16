import openai

from src.generator.PromptGenerator import PromptGenerator


def ask_gpt(model, problem, program_file, prompt_fixes):
    prompt_repair = PromptGenerator(['prompts/repair_intro',
                                     problem + '/description',
                                     program_file,
                                     'prompts/repair_instructions']).get_prompt()

    conversation = [{'role': 'user', 'content': prompt_repair}]

    answer = openai.ChatCompletion.create(
        model=model,
        messages=conversation,
        temperature=0
    )
    fixed_program = answer['choices'][0]['message']['content']

    conversation.append({'role': 'assistant', 'content': fixed_program})
    conversation.append({'role': 'user', 'content': prompt_fixes})
    answer = openai.ChatCompletion.create(
        model=model,
        messages=conversation,
        temperature=0
    )
    fixes = answer['choices'][0]['message']['content']
    return fixed_program, fixes
