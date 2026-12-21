class Plant:
    def __init__(self, name: str, height: float, date: int) -> None:
        self._name = name
        self._height = height
        self._date = date
        self._stats = self.Stats()

    def show(self) -> None:
        print(f"{self._name}: {self._height}cm, {self._date} days old")
        self._stats.update_show()

    @staticmethod
    def year_old(days: int) -> None:
        if days > 365:
            print(f"Is {days} more than a year? -> True")
        else:
            print(f"Is {days} more than a year? -> False")

    @classmethod
    def create_unknown(cls) -> Plant:
        cls._name = "Unknown plant"
        return cls(cls._name.capitalize(), 0.0, 0)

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
        print(f"[asking the {self._name.casefold()} to grow and bloom]")
        self._has_bloomed = True

    def grow(self, growth_rate: float) -> None:
        if not self._has_grown:
            self._height += growth_rate
            self._has_grown = True
            self._stats.update_grow()

    def age(self, days: int) -> None:
        if not self._has_aged:
            self._date += days
            self._has_aged = True
            self._stats.update_age()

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
        self._stats.update_show()


class Seed(Flower):
    def __init__(
        self, name: str, height: float, date: int, color: str, seeds: int
    ) -> None:
        super().__init__(name, height, date, color)
        self._seeds = seeds
        self._save_seed_count = seeds

    def bloom(self) -> None:
        print(f"[asking the {self._name.casefold()} to grow, age and bloom]")
        self._has_bloomed = True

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
        self._stats.update_show()


class Tree(Plant):
    class Stats(Plant.Stats):
        def __init__(self) -> None:
            super().__init__()
            self._shade = 0

        def update_shade_count(self) -> None:
            self._shade += 1

        def show_shade_count(self) -> None:
            print(f"{self._shade} shade")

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
        if isinstance(Plant, Tree):
            self._stats.update_shade_count()
        self._shade_status = True

    def show(self) -> None:
        print(
            f"{self._name.capitalize()}: {self._height}cm, "
            f"{self._date} days old"
        )
        print(f" Trunk diameter: {round(self._trunk_diameter, 2)}cm")
        if self._shade_status:
            print(
                f"Tree {self._name.capitalize()} now produces a shade of "
                f"{self._height}cm long and "
                f"{self._trunk_diameter}cm wide."
            )
        else:
            print(f"Tree {self._name.capitalize()} doesn't produce shade yet.")
        self._stats.update_show()


def show_stats(plant: Plant) -> None:
    print(
        f"[statistics for {plant._name.capitalize()}]\n"
        f"Stats: {plant._stats._grow} grow, {plant._stats._age} age,"
        f" {plant._stats._show} show"
    )
    if isinstance(plant, Tree):
        plant._stats.show_shade_count()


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
        seed.check_bloom_status()
        seed.show()
        seed.bloom()
        seed.grow(30)
        seed.age(20)
        seed.check_bloom_status()
        seed.show()
        show_stats(seed)

    print("\n=== Anonymous")
    for unknown in unknowns:
        unknown.show()
        show_stats(unknown)


if __name__ == "__main__":
    ft_garden_analytics()
