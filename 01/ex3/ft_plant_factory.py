class Plant:
    def __init__(self, name: str, height: float, date: int) -> None:
        self.name = name
        self.height = height
        self.date = date

    def show(self) -> None:
        print(f"{self.name}: {self.height}cm, {self.date} days old")


def ft_plant_factory() -> None:
    plants = [
        Plant("Rose", 25.0, 30),
        Plant("Oak", 200.0, 365),
        Plant("Cactus", 5.0, 90),
        Plant("Sunflower", 80.0, 45),
        Plant("Fern", 15.0, 120)
    ]

    print("=== Plant Factory Output ===\n")
    for plant in plants:
        print("Created: ", end="")
        plant.show()
    print()


if __name__ == "__main__":
    ft_plant_factory()
