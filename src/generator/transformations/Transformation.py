from abc import ABC, abstractmethod


class Transformation(ABC):

    @abstractmethod
    def apply(self, program_path: str):
        pass
