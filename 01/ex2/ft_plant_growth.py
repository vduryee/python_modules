class Plant:
    def __init__(self, name: str, height: float, date: int) -> None:
        self.name = name
        self.height = height
        self.date = date
        self.new_height = self.height

    def grow(self) -> None:
        if self.name == "Rose":
            self.height = round(self.height + 0.8, 2)
        else:
            self.height = round(self.height + 0.2, 2)

    def age(self) -> None:
        self.date += 1

    def show(self) -> None:
        print(f"{self.name}: {self.height}cm, {self.date} days old\n")

    def total_growth(self) -> None:
        print(
            f"=== Growth this week: "
            f"{round(self.height - self.new_height, 2)}cm\n"
        )


def ft_plant_date() -> None:
    plants = [Plant("Rose".capitalize(), 25.0, 30)]
    print("=== Garden Plant Growth ===")
    for plant in plants:
        plant.show()
        for i in range(8):
            if i == 7:
                break
            print(f"=== Day {i + 1} ===")
            plant.age()
            plant.grow()
            plant.show()
        plant.total_growth()


if __name__ == "__main__":
    ft_plant_date()
