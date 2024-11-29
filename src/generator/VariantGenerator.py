import os
from typing import List

from src.generator.transformations.Transformation import Transformation
from src.utils.FileUtils import create_folder
from src.utils.GeneratorUtils import delete_variants
from src.utils.RunnerUtils import get_buggy_program_path


class VariantGenerator:

    def __init__(self, transformations: List[Transformation]):
        self.transformations = transformations

    def generate_variants(self, program) -> int:
        variants = os.path.join(program, 'variants')
        create_folder(variants)  # if it does not already exist
        initial_variants = len([variant for variant in os.listdir(variants)])
        for transformation in self.transformations:
            transformation.apply(variants, get_buggy_program_path(program))
        os.system('black -q ' + variants)  # format the generated files
        final_variants = len([variant for variant in os.listdir(variants)])
        return final_variants - initial_variants

    def generate_all(self):
        for problem in [f.path for f in os.scandir('problems') if f.is_dir()]:
            print('Generating variants for problem: ' + problem)
            counter = 0
            for program in [f.path for f in os.scandir(problem) if f.is_dir() and f.name != 'testcases']:
                print('Program: ' + program)
                number = self.generate_variants(program)
                print('Finished generating %d variants for program: %s\n' % (number, program))
                counter += number
            print('Finished generating all %d variants for problem: %s\n' % (counter, problem))

    @staticmethod
    def delete_all(transformations: List[Transformation]):
        names = [transformation.name() for transformation in transformations]
        delete_variants(names)
