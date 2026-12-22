class Plant:
    def __init__(self, name: str, size: int, age: int) -> None:
        self.name = name
        self.size = size
        self.age = age

    def show(self) -> None:
        print(f"{self.name}: {self.size}cm, {self.age} days old")


def ft_garden_data() -> None:
    rose: Plant = Plant('Rose', 25, 30)
    sunflower: Plant = Plant('Sunflower', 80, 45)
    cactus: Plant = Plant('Cactus', 15, 120)
    print("=== Garden Plant Registry ===\n")
    rose.show()
    sunflower.show()
    cactus.show()


if __name__ == "__main__":
    ft_garden_data()
