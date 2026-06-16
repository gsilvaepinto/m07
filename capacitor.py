from ex1 import HealingCreatureFactory, TransformCreatureFactory
from ex1.capabilities import HealCapability, TransformCapability


def healing_factory(factory: HealingCreatureFactory):
    print("Testing Creature with healing capability")
    print(" base:")
    base_creature = factory.create_base()
    print(base_creature.describe())
    print(base_creature.attack())

    if isinstance(base_creature, HealCapability):
        print(base_creature.heal())

    print(" evolved:")
    evolved_creature = factory.create_evolved()
    print(evolved_creature.describe())
    print(evolved_creature.attack())
    if isinstance(evolved_creature, HealCapability):
        print(evolved_creature.heal())


def transforming_factory(factory: TransformCreatureFactory):
    print("Testing Creature with transform capability")
    print(" base:")
    base_creature = factory.create_base()
    print(base_creature.describe())

    if isinstance(base_creature, TransformCapability):
        print(base_creature.attack())
        print(base_creature.transforme())
        print(base_creature.attack())
        print(base_creature.revert())

    print(" evolved:")
    evolved_creature = factory.create_evolved()
    print(evolved_creature.describe())

    if isinstance(base_creature, TransformCapability):
        print(evolved_creature.attack())
        print(base_creature.attack())
        print(base_creature.transforme())
        print(base_creature.attack())
        print(base_creature.revert())


def main() -> None:
    healing_creatures = HealingCreatureFactory()
    healing_factory(healing_creatures)
    print("\n")
    transforming_creatures = TransformCreatureFactory()
    transforming_factory(transforming_creatures)


if __name__ == "__main__":
    main()
