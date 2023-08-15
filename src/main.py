import openai

from src.generator.PromptGenerator import PromptGenerator

openai.api_key_path = 'api_key'


def main():
    prompt_repair = PromptGenerator(["prompts/repair_intro",
                                     "problems/problem_1_GCD/description",
                                     "problems/problem_1_GCD/prog_2/buggy.py",
                                     "prompts/repair_instructions"]).get_prompt()
    answer = openai.ChatCompletion.create(
        model='gpt-3.5-turbo',
        messages=[
            {'role': 'user',
             'content': prompt_repair}
        ],
        temperature=0
    )
    fixed_program = answer['choices'][0]['message']['content']
    print(fixed_program)


if __name__ == '__main__':
    main()
