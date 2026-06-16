from abc import ABC, abstractmethod
import typing


class HealCapability(ABC):
    @abstractmethod
    def heal(self, target: typing.Any = None) -> str:
        pass


class TransformCapability(ABC):
    def __init__(self):
        self._transforme_state = False

    @abstractmethod
    def transforme(self) -> str:
        pass

    @abstractmethod
    def revert(self) -> str:
        pass
