class Plant:
    def __init__(self, name: str, height: float, date: int) -> None:
        self._name = name
        self._height = height
        self._date = date

    def show(self) -> None:
        print(f"{self._name}: {self._height}cm, {self._date} days old")

    def set_height(self, height: float) -> None:
        if round(height, 2) <= 0.0:
            print(
                f"{self._name}: Incorrect value, height cannnot be negative."
            )
            print("Height update rejected.")
        else:
            self._height = round(height, 2)

    def set_age(self, age: int) -> None:
        if age <= 0:
            print(f"{self._name}Incorrect value, age cannot be negative.")
            print("Age update rejected.")
        else:
            self._date = age

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> float:
        return self._date

    def get_name(self) -> str:
        return self._name


def ft_garden_security() -> None:
    plants = [Plant("Rose", 15.0, 10)]
    print("=== Garden Security System ===")
    for plant in plants:
        print("Plant created: ", end="")
        plant.show()
        plant.set_height(10.0)
        plant.set_age(30)
        print(f"Height updated: {plant.get_height()}cm")
        print(f"Age updated: {plant.get_age()} days\n")
        plant.set_height(-10.0)
        plant.set_age(-10)
        print()
        print(
            f"Current state: {plant.get_name()}:"
            f"{plant.get_height()}cm, {plant.get_age()} days old"
        )


if __name__ == "__main__":
    ft_garden_security()
