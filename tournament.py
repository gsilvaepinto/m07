import typing
from ex0.factories import FlameFactory, AquaFactory
from ex1 import HealingCreatureFactory, TransformCreatureFactory
from ex2 import NormalStrategy, AggressiveStrategy, DefensiveStrategy
from ex0.factories import CreatureFactory
from ex2.strategies import BattleStrategy
from ex2.exceptions import InvalidStrategyError


opponet = typing.Tuple[CreatureFactory, BattleStrategy]


def tornament(tornament_name: str, opponents: typing.List[opponet]):
    print(f"Tournament {tornament_name}")

    creatures_strategies = []
    for factory, strategy in opponents:
        creature = factory.create_base()
        if not strategy.is_valid(creature):
            class_name = strategy.__class__.__name__
            strategy_name = class_name.replace('Strategy', '').lower()
            print(
                "Battle error, aborting tournament: Invalid Creature "
                f"{creature.name} for this {strategy_name} strategy"
            )
            return
        creatures_strategies.append((creature, strategy))

    opponents_info = ", ".join(
        f"({creature.name}+"
        f"{strategy.__class__.__name__.replace('Strategy', '')})"
        for creature, strategy in creatures_strategies
    )
    print(f"[ {opponents_info} ]")

    print("*** Tournament ***")
    print(f"{len(opponents)} opponents involved")

    num_creatures = len(creatures_strategies)
    for i in range(num_creatures):
        for j in range(i + 1, num_creatures):
            print("\n* Battle *")
            creature1, strategy1 = creatures_strategies[i]
            creature2, strategy2 = creatures_strategies[j]
            print(f"{creature1.describe()}")
            print(" vs.")
            print(f"{creature2.describe()}")
            print(" now fight!")
            try:
                print(strategy1.act(creature1))
                print(strategy2.act(creature2))
            except InvalidStrategyError as e:
                print(f"Battle error, aborting tournament: {e}")
                return


def main():
    flame_factory = FlameFactory()
    aqua_factory = AquaFactory()
    healing_creature_factory = HealingCreatureFactory()
    transform_creature_factory = TransformCreatureFactory()

    normal_strategy = NormalStrategy()
    aggressive_strategy = AggressiveStrategy()
    defensive_strategy = DefensiveStrategy()

    tornament_0 = [
        (flame_factory, normal_strategy),
        (healing_creature_factory, normal_strategy)
    ]

    tornament_1 = [
        (flame_factory, aggressive_strategy),
        (healing_creature_factory, defensive_strategy)
    ]

    tornament_2 = [
        (aqua_factory, normal_strategy),
        (healing_creature_factory, defensive_strategy),
        (transform_creature_factory, aggressive_strategy)
    ]
    tornament("0 (basic)", tornament_0)
    print("END\n")
    tornament("1 (basic)", tornament_1)
    print("END\n")
    tornament("2 (basic)", tornament_2)


if __name__ == "__main__":
    main()
