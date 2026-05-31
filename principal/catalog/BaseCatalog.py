from abc import ABC, abstractmethod

class BaseCatalog(ABC):

    @abstractmethod
    def gerar_catalogo(self):
        pass