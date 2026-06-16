from ex0.factories import CreatureFactory, FlameFactory, AquaFactory


def testing_factories(factory: CreatureFactory):
    print("Testing factory")
    base_creature = factory.create_base()
    evolved_creature = factory.create_evolved()

    print(base_creature.describe())
    print(base_creature.attack())
    print(evolved_creature.describe())
    print(evolved_creature.attack())


def testing_battle(factory1: CreatureFactory, factory2: CreatureFactory):
    print("Testing battle")
    base_creature1 = factory1.create_base()
    base_creature2 = factory2.create_base()

    print(f"{base_creature1.describe()}\n vs.\n{base_creature2.describe()}\n"
          f" fight!")

    print(f"{base_creature1.attack()}\n{base_creature2.attack()}")


def main() -> None:
    flame_factory = FlameFactory()
    aqua_factory = AquaFactory()

    testing_factories(flame_factory)
    print()
    testing_factories(aqua_factory)
    print()
    testing_battle(flame_factory, aqua_factory)


if __name__ == "__main__":
    main()
