class Plant:
    def __init__(self, name: str, height: float, date: int) -> None:
        self._name = name
        self._height = height
        self._date = date

    def show(self) -> None:
        print(f"{self._name}: {self._height}cm, {self._date} days old")

    def grow(self) -> None:
        self._height = round(self._height + 2.1, 2)

    def age(self) -> None:
        self._date += 1


class Flower(Plant):
    def __init__(
        self, name: str, height: float, date: int, color: str
    ) -> None:
        super().__init__(name, height, date)
        self._color = color
        self._has_bloomed = False

    def bloom(self) -> None:
        print(f"[asking the {self._name.casefold()} to bloom]")
        self._has_bloomed = True

    def show(self) -> None:
        super().show()
        print(f" Color: {self._color.casefold()}")
        if self._has_bloomed:
            print(f" {self._name.capitalize()} is blooming beautifully!")
        else:
            print(f" {self._name.capitalize()} has not bloomed yet.")


class Tree(Plant):
    def __init__(
        self, name: str, height: float, date: int, trunk_diameter: float
    ) -> None:
        super().__init__(name, height, date)
        self._trunk_diameter = trunk_diameter
        self._shade_status = False

    def produce_shade(self) -> None:
        print(
            f"[asking the {self._name.casefold()} to produce shade]\n"
            f"Tree {self._name.capitalize()} now produces a shade of "
            f"{self._height}cm long and "
            f"{self._trunk_diameter}cm wide."
        )
        self._shade_status = True

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {round(self._trunk_diameter, 2)}cm")
        if not self._shade_status:
            print(f"Tree {self._name.capitalize()} doesn't produce shade yet.")


class Vegetable(Plant):
    def __init__(
        self, name: str, height: float, date: int,
        harvest_season: str, nutritional_value: int
    ) -> None:
        super().__init__(name, height, date)
        self._harvest_season = harvest_season
        self._nutritional_value = nutritional_value

    def age(self) -> None:
        super().age()
        self._nutritional_value += 1

    def growth(self) -> None:
        print(
            f"[make {self._name.casefold()} grow and age for "
            f"{self._nutritional_value} days]"
        )

    def show(self) -> None:
        super().show()
        print(f" Harvest season: {self._harvest_season.capitalize()}")
        print(f" Nutritional value: {self._nutritional_value}")


def ft_plant_types() -> None:
    print("=== Garden Plant Types ===\n")
    flowers = [Flower("Rose", 15.0, 10, "Red")]

    trees = [Tree("Oak", 200.0, 365, 5.0)]

    vegetables = [Vegetable("Tomato", 5.0, 10, "April", 0)]

    for flower in flowers:
        print("=== Flower")
        flower.show()
        flower.bloom()
        flower.show()
        print()

    for tree in trees:
        print("=== Tree")
        tree.show()
        tree.produce_shade()
        print()

    for vegetable in vegetables:
        print("=== Vegetable")
        vegetable.show()
        for i in range(20):
            vegetable.age()
            vegetable.grow()
        vegetable.growth()
        vegetable.show()


if __name__ == "__main__":
    ft_plant_types()
