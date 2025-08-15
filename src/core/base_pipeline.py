from abc import ABC, abstractmethod

class BasePipeline(ABC):
    @abstractmethod
    def train(self, config):
        pass

    @abstractmethod
    def test(self, config):
        pass
