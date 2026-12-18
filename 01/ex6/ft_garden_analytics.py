class Plant:
    def __init__(self, name: str, height: float, date: int) -> None:
        self._name = name
        self._height = height
        self._date = date

    def show(self) -> None:
        print(f"{self._name}: {self._height}cm, {self._date} days old")
    
    
    @staticmethod
    def year_old(days: int) -> None:
        if days > 365:
            print(f"Is {days} more than a year? -> True")
        else:
            print(f"Is {days} more than a year? -> False")


class Flower(Plant):
    def __init__(
        self, name: str, height: float, date: int, color: str
    ) -> None:
        super().__init__(name, height, date)
        self._color = color
        self._has_bloomed = False
        self._has_grown = False
        self._has_aged = False

    def bloom(self) -> None:
        print(f"[asking the {self._name.casefold()} to bloom]")
        self._has_bloomed = True

    def grow(self, growth_rate: float) -> None:
        if not self._has_grown:
            self._height = round(
                self._height + (growth_rate * self._nutritional_value), 2
            )
            self._has_grown = True

    def age(self, days: int) -> None:
        if not self._has_aged:
            self._nutritional_value = days
            self._date += days
            self._has_aged = True

    def has_grown_and_aged(self) -> bool:
        if self._has_grown & self._has_aged:
            print(
                f"[make {self._name.casefold()} grow and age for "
                f"{self._nutritional_value} days]"
            )
            return True
        else:
            return False

    def show(self) -> None:
        print(
            f"{self._name.capitalize()}: {self._height}cm, "
            f"{self._date} days old\n"
            f" Color: {self._color.casefold()}"
        )
        if self._has_bloomed:
            print(f" {self._name.capitalize()} is blooming beautifully!")
        else:
            print(f" {self._name.capitalize()} has not bloomed yet.")

    class Stats:
        def __init__(self) -> None:
            self._grow = 0
            self._age = 0
            self._show = 0

        def update_stats(self) -> None:
            pass

        def show_stats(self):
            print(f"Stats: {self._grow} grow, {self._age} age, {self._show} show")

class Seed(Flower):
    def __init__(
        self, name: str, height: float, date: int, color :str, seeds: int
    ) -> None:
        super().__init__(name, height, date, color)
        self._seeds = seeds
        self._save_seed_count = seeds

    def check_bloom_status(self) -> None:
        if not self._has_bloomed:
            self._seeds = 0
        else:
            self._seeds = self._save_seed_count

    def show(self) -> None:
        print(
            f"{self._name.capitalize()}: {self._height}cm, "
            f"{self._date} days old\n"
            f" Color: {self._color.casefold()}"
        )
        if self._has_bloomed:
            print(f" {self._name.capitalize()} is blooming beautifully!")
        else:
            print(f" {self._name.capitalize()} has not bloomed yet.")
        print(f" Seeds: {self._seeds}")


class Tree(Plant):
    def __init__(
        self, name: str, height: float, date: int, trunk_diameter: float
    ) -> None:
        super().__init__(name, height, date)
        self._trunk_diameter = trunk_diameter
        self._shade = False

    def produce_shade(self) -> None:
        print(f"[asking the {self._name.casefold()} to produce shade]")
        self._shade = True

    def show(self) -> None:
        print(
            f"{self._name.capitalize()}: {self._height}cm, "
            f"{self._date} days old"
        )
        print(f" Trunk diameter: {round(self._trunk_diameter, 2)}cm")
        if self._shade:
            print(
                f"Tree {self._name.capitalize()} now produces a shade of "
                f"{self._height}cm long and "
                f"{self._trunk_diameter}cm wide."
            )
        else:
            print(f"Tree {self._name.capitalize()} doesn't produce shade yet.")


def ft_garden_analytics() -> None:
    print("=== Garden Statistics ===\n")

    flowers = [Flower("Rose", 15.0, 10, "Red")]
    seeds = [Seed("Rose", 15.0, 10, "Red", 30)]
    trees = [Tree("Oak", 200.0, 365, 5.0)]

    # print("=== Check year-old")
    # days = [30, 500]
    # for day in days:
    #     Plant.year_old(day)

    # for flower in flowers:
    #     print("=== Flower")
    #     flower.show()
    #     flower.bloom()
    #     flower.show()
    #     print()

    for seed in seeds:
        print("=== Seeds")
        seed.check_bloom_status()
        seed.show()
        seed.bloom()
        seed.check_bloom_status()
        seed.show()

    # for tree in trees:
    #     print("=== Tree")
    #     tree.show()
    #     tree.produce_shade()
    #     tree.show()
    #     print()

    # for vegetable in vegetables:
    #     print("=== Vegetable")
    #     vegetable.show()
    #     vegetable.age(20)
    #     vegetable.grow(2.1)
    #     vegetable.show()


if __name__ == "__main__":
    ft_garden_analytics()
