class Plant:
    def __init__(self, name: str, size: float, date: int) -> None:
        self.name = name
        self.size = size
        self.date = date

    def grow(self) -> None:
        if self.name == "Rose":
            self.size = round(self.size + 0.8, 2)
        else:
            self.size = round(self.size + 0.2, 2)

    def age(self) -> None:
        for i in range(8):
            print(f"{self.name}: {self.size}cm, {self.date} days old")
            if i == 7:
                break
            print(f"=== Day {i + 1} ===")
            self.grow()
            self.date += 1


def ft_plant_date() -> None:
    rose: Plant = Plant("Rose", 25.0, 30)
    total_growth = rose.size
    print("=== Garden Plant Growth ===")
    rose.age()
    print(f"Growth this week: {round(rose.size - total_growth, 2)}cm")


if __name__ == "__main__":
    ft_plant_date()
