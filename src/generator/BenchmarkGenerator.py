import os
import random
from random import sample

from src.utils.FileUtils import get_extension, name_without_extension, create_folder


class BenchmarkGenerator:

    def __init__(self, number, random_seed=42):
        self.number = number
        random.seed(random_seed)

    def select(self):
        for question in [f.path for f in os.scandir('problems') if f.is_dir() and f.name.startswith('question')]:
            print('Selecting benchmarks for question: ' + question)
            programs = [f.path for f in os.scandir(question) if f.is_file() and get_extension(f.path) == '.py']
            assert self.number <= len(programs)
            benchmarks = sample(programs, self.number)
            for benchmark in benchmarks:
                benchmark_name = name_without_extension(benchmark)
                program_name = benchmark_name.replace('wrong', 'prog')
                program_path = os.path.join(question, program_name)
                create_folder(program_path)
                os.rename(benchmark, os.path.join(program_path, 'buggy.py'))
