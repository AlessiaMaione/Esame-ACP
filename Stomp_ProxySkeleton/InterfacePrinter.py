from abc import ABC, abstractmethod

class InterfacePrinter(ABC):
    
    @abstractmethod
    def print(self, pathFile, tipo):
        raise NotImplementedError