def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    if unit == "packets":
        unit_type = "available"
    elif unit == "grams":
        unit_type = "total"
    elif unit == "area":
        unit_type = "square meters"
    else:
        print("Unknown type")
        return

    print(f"{str} seeds: {int} {unit} {unit_type}")
