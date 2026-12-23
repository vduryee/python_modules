def pr_color(c: str, s: str, newline: bool = True) -> None:
    ending = "\n" if newline else ""
    if c == "r":
        print("\033[91m{}\033[00m{}".format(s, ending))
    elif c == "g":
        print("\033[92m{}\033[00m{}".format(s, ending))
    elif c == "b":
        print("\033[38;5;12m{}\033[00m{}".format(s, ending))
    elif c == "y":
        print("\033[93m{}\033[00m{}".format(s, ending))


class GardenError(Exception):
    def __init__(self, message: str = "unknown garden error") -> None:
        super().__init__(message)


class PlantError(GardenError):
    def __init__(self, message: str = "unknown plant error") -> None:
        super().__init__(message)


class WaterError(GardenError):
    def __init__(self, message: str = "unknown watering error") -> None:
        super().__init__(message)


def water_plant(plant_name: str) -> None:
    if plant_name == plant_name.capitalize():
        print(
            f"Watering {plant_name}: "
            "\033[92m{}\033[00m".format("[OK]")
        )
    else:
        raise PlantError(f"Invalid plant name to water: \'{plant_name}\'")


def test_watering_system(plants: list[str]) -> None:
    pr_color("b", "Opening watering system", newline=False)
    try:
        for plant in plants:
            water_plant(plant)
    except PlantError as error:
        pr_color("r", f"Caught PlantError: {error}", newline=False)
        pr_color(
            "y", ".. ending tests and returning to main", newline=False
        )
        return
    finally:
        pr_color("b", "Closing watering system")


def create_plants(signal: int) -> list[str]:
    plants = ["tomato", "lettuce", "carrots"]
    size = 0
    for _ in plants:
        size += 1
    if signal == 1:
        print("=== Testing valid plants...\n")
        i = 0
        while i < size:
            plants[i] = plants[i].capitalize()
            i += 1
    elif signal == 0:
        print("=== Testing invalid plants...\n")
        plants[0] = plants[0].capitalize()
    return plants


def ft_finally_block() -> None:
    print("=== Garden Watering System ===\n")
    index = [1, 0]
    for i in index:
        plants = create_plants(i)
        test_watering_system(plants)
    print("Cleanup always happens, even with errors!\n")


if __name__ == "__main__":
    ft_finally_block()
