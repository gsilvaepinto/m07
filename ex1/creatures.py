from ex0.creatures import Creature
from ex1.capabilities import HealCapability, TransformCapability
import typing


class Sproutling(Creature, HealCapability):
    def __init__(self):
        super().__init__("Sproutling", "Grass")

    def attack(self):
        return "Sproutling uses Vine Whip!"

    def heal(self, target: typing.Any = None):
        return "Sproutling heals itself for a small amount"


class Bloomelle(Creature, HealCapability):
    def __init__(self):
        super().__init__("Bloomelle", "Grass/Fairy")

    def attack(self) -> str:
        return "Bloomelle uses Petal Dance!"

    def heal(self, target: typing.Any = None) -> str:
        return "Bloomelle heals itself and others for a large amount"


class Shiftling(Creature, TransformCapability):
    def __init__(self):
        super().__init__("Shiftling", "Normal")
        TransformCapability.__init__(self)

    def attack(self) -> str:
        if self._transforme_state:
            return "Shiftling performs a boosted strike!"
        return "Shiftling attacks normally."

    def transforme(self) -> str:
        self._transforme_state = True
        return "Shiftling shifts into a sharper form!"

    def revert(self) -> str:
        self._transforme_state = False
        return "Shiftling returns to normal."


class Morphagon(Creature, TransformCapability):
    def __init__(self):
        super().__init__("Morphagon", "Normal/Dragon")
        TransformCapability.__init__(self)

    def attack(self) -> str:
        if self._transforme_state:
            return "Morphagon unleashes a devastating morph strike!"
        return "Morphagon attacks normally."

    def transforme(self) -> str:
        self._transforme_state = True
        return "Morphagon morphs into a dragonic battle form!"

    def revert(self) -> str:
        self._transforme_state = False
        return "Morphagon stabilizes its form."
