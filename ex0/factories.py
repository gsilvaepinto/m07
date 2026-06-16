from abc import ABC, abstractmethod
from ex0.creatures import Creature, Flameling, Pyrodon, Aquabub, Torragon


class CreatureFactory(ABC):  # Factory Template
    def __init__(self):
        super().__init__()

    @abstractmethod
    def create_base(self) -> Creature:
        pass

    @abstractmethod
    def create_evolved(self) -> Creature:
        pass


# Factorys
class FlameFactory(CreatureFactory):
    def __init__(self):
        super().__init__()

    def create_base(self) -> Creature:
        return Flameling()

    def create_evolved(self) -> Creature:
        return Pyrodon()


class AquaFactory(CreatureFactory):
    def __init__(self):
        super().__init__()

    def create_base(self) -> Creature:
        return Aquabub()

    def create_evolved(self) -> Creature:
        return Torragon()
