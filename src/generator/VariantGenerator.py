import os
from typing import List

from src.generator.transformations.Transformation import Transformation
from src.utils.FileUtils import create_folder, delete_variants


class VariantGenerator:

    def __init__(self, transformations: List[Transformation]):
        self.transformations = transformations

    def generate_variants(self, program):
        variants = os.path.join(program, 'variants')
        create_folder(variants)
        for transformation in self.transformations:
            transformation.apply(variants, os.path.join(program, 'buggy.py'))

    def generate_all(self):
        for problem in [f.path for f in os.scandir('problems') if f.is_dir()]:
            for program in [f.path for f in os.scandir(problem) if f.is_dir()]:
                self.generate_variants(program)

    @staticmethod
    def delete_all():
        delete_variants()
