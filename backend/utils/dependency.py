from abc import ABC, abstractmethod


class DependencyFactory(ABC):
    @abstractmethod
    def __init__(self):
        raise NotImplementedError
