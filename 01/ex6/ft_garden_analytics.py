class Plant:
    def __init__(self, name: str, height: float, date: int) -> None:
        self._name = name
        self._height = height
        self._date = date
        self._stats = self.Stats()

    def show(self) -> None:
        print(f"{self._name}: {self._height}cm, {self._date} days old")
        self._stats.update_show()

    def grow(self, growth_rate: float) -> None:
        self._height += growth_rate
        self._stats.update_grow()

    def age(self, days: int) -> None:
        self._date += days
        self._stats.update_age()

    @staticmethod
    def year_old(days: int) -> bool:
        if days > 365:
            print(f"Is {days} more than a year? -> True")
            return True
        else:
            print(f"Is {days} more than a year? -> False")
            return False

    @classmethod
    def create_unknown(cls) -> Plant:
        return cls("Unknown plant", 0.0, 0)

    class Stats():
        def __init__(self) -> None:
            self._grow = 0
            self._age = 0
            self._show = 0

        def update_grow(self) -> None:
            self._grow += 1

        def update_age(self) -> None:
            self._age += 1

        def update_show(self) -> None:
            self._show += 1

        def stats_display(self) -> None:
            print(
                f"Stats: {self._grow} grow, {self._age} age,"
                f" {self._show} show"
            )


class Flower(Plant):
    def __init__(
        self, name: str, height: float, date: int, color: str
    ) -> None:
        super().__init__(name, height, date)
        self._color = color
        self._has_bloomed = False
        self._stats = self.Stats()

    def bloom(self) -> None:
        print(f"[asking the {self._name.casefold()} to grow and bloom]")
        self._has_bloomed = True

    def show(self) -> None:
        super().show()
        print(f" Color: {self._color.casefold()}")
        if self._has_bloomed:
            print(f" {self._name.capitalize()} is blooming beautifully!")
        else:
            print(f" {self._name.capitalize()} has not bloomed yet.")


class Seed(Flower):
    def __init__(
        self, name: str, height: float, date: int, color: str, seeds: int
    ) -> None:
        super().__init__(name, height, date, color)
        self._seeds = 0
        self._save_seed_count = seeds
        self._stats = self.Stats()

    def bloom(self) -> None:
        super().bloom()
        self._seeds = self._save_seed_count

    def show(self) -> None:
        super().show()
        print(f" Seeds: {self._seeds}")


class Tree(Plant):
    class Stats(Plant.Stats):
        def __init__(self) -> None:
            super().__init__()
            self._shade = 0

        def update_shade_count(self) -> None:
            self._shade += 1

        def show_shade_count(self) -> None:
            print(f"{self._shade} shade")

        def stats_display(self) -> None:
            super().stats_display()
            if isinstance(Plant, Tree):
                self.show_shade_count()

    def __init__(
        self, name: str, height: float, date: int, trunk_diameter: float
    ) -> None:
        super().__init__(name, height, date)
        self._trunk_diameter = trunk_diameter
        self._shade_status = False
        self._stats = self.Stats()
    _stats: Stats

    def produce_shade(self) -> None:
        print(f"[asking the {self._name.casefold()} to produce shade]")
        self._stats.update_shade_count()
        self._shade_status = True

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {round(self._trunk_diameter, 2)}cm")
        if self._shade_status:
            print(
                f"Tree {self._name.capitalize()} now produces a shade of "
                f"{self._height}cm long and "
                f"{self._trunk_diameter}cm wide."
            )
        else:
            print(f"Tree {self._name.capitalize()} doesn't produce shade yet.")


def show_stats(plant: Plant) -> None:
    plant._stats.stats_display()


def ft_garden_analytics() -> None:
    print("=== Garden Statistics ===")

    flowers = [Flower("Rose", 15.0, 10, "Red")]
    seeds = [Seed("Sunflower", 80, 45, "Yellow", 42)]
    trees = [Tree("Oak", 200.0, 365, 5.0)]
    unknowns = [Plant.create_unknown()]

    print("\n=== Check year-old")
    days = [30, 500]
    for day in days:
        Plant.year_old(day)

    print("\n=== Flower")
    for flower in flowers:
        flower.show()
        show_stats(flower)
        flower.bloom()
        flower.grow(8)
        flower.show()
        show_stats(flower)

    print("\n=== Tree")
    for tree in trees:
        tree.show()
        show_stats(tree)
        tree.produce_shade()
        tree.show()
        show_stats(tree)

    print("\n=== Seeds")
    for seed in seeds:
        seed.show()
        seed.bloom()
        seed.grow(30)
        seed.age(20)
        seed.show()
        show_stats(seed)

    print("\n=== Anonymous")
    for unknown in unknowns:
        unknown.show()
        show_stats(unknown)


if __name__ == "__main__":
    ft_garden_analytics()
