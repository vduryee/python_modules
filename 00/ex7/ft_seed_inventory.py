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

    if (seed_type != "lettuce"):
        print(f"{seed_type.capitalize()} seeds: {quantity} {unit} {unit_type}")
    else:
        print(f"{seed_type.capitalize()} seeds: covers {quantity} {unit_type}")
