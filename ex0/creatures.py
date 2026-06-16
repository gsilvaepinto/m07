from abc import ABC, abstractmethod


class Creature(ABC):  # Creature Template
    def __init__(self, name: str, type: str):
        self.name = name
        self.creature_type = type

    @abstractmethod
    def attack(self) -> str:
        pass

    def describe(self):
        return f"{self.name} is a {self.creature_type} type Creature"


# Creatures
class Flameling(Creature):
    def __init__(self):
        super().__init__("Flameling", "Fire")

    def attack(self) -> str:
        return "Flameling uses Ember!"


class Pyrodon(Creature):
    def __init__(self):
        super().__init__("Pyrodon", "Fire")

    def attack(self):
        return "Pyrodon uses Flamethrower!"


class Aquabub(Creature):
    def __init__(self):
        super().__init__("Aquabub", "Water")

    def attack(self):
        return "Aquabub uses Water Gun!"


class Torragon(Creature):
    def __init__(self):
        super().__init__("Torragon", "Water")

    def attack(self):
        return "Torragon uses Hydro Pump!"
