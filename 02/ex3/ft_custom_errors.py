def pr_color(c: str, s: str, newline: bool = True) -> None:
    ending = "\n" if newline else ""
    if c == "r":
        print("\033[91m{}\033[00m{}".format(s, ending))
    elif c == "g":
        print("\033[92m{}\033[00m{}".format(s, ending))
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


def test_garden_error() -> None:
    print("Testing catching all garden errors...")
    garden_errors = [
                    PlantError("The tomato plant is wilting!"),
                    WaterError("Not enough water in the tank!")
                ]
    for garden_error in garden_errors:
        try:
            raise garden_error
        except GardenError as error:
            pr_color("r", f"Caught GardenError: {error}", newline=False)


def test_plant_error() -> None:
    print("Testing PlantError...")
    try:
        raise PlantError("The tomato plant is wilting!")
    except PlantError as error:
        pr_color("r", f"Caught PlantError: {error}")


def test_water_error() -> None:
    print("Testing WaterError...")
    try:
        raise WaterError("Not enough water in the tank!")
    except WaterError as error:
        pr_color("r", f"Caught WaterError: {error}")


def ft_custom_errors() -> None:
    print("=== Custom Garden Errors Demo ===\n")
    test_plant_error()
    test_water_error()
    test_garden_error()
    pr_color("g", "\nAll custom error types work correctly!")


if __name__ == "__main__":
    ft_custom_errors()
