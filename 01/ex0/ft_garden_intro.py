def ft_garden_intro(name: str, size: int, age: int) -> None:
    print("=== Welcome to My Garden ===\n")
    print(f"Plant: {name}")
    print(f"Height: {size}cm")
    print(f"Age: {age} days\n")
    print("=== End of Program ===")


if __name__ == "__main__":
    ft_garden_intro("Rose", 25, 30)
