from abc import ABC, abstractmethod


class Transformation(ABC):

    @abstractmethod
    def apply(self, variants_folder: str, program_path: str):
        pass
