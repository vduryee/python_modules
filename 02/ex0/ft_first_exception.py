def input_temperature(temp_str: str) -> int:
    print(f"Input data is \"{temp_str}\"")
    return int(temp_str)


def test_temperature(temp_str: str) -> None:
    try:
        temp = input_temperature(temp_str)
    except ValueError:
        print(
            f"Caught input_temperature error: invalid literal "
            f"for int() with base 10: \"{temp_str}\"\n"
        )
    else:
        print(f"Temperature is now {temp}°C\n")


def ft_first_exception():
    print("=== Garden Temperature ===\n")
    test_temperature("25")
    test_temperature("abc")
    print("All tests completed - program didn't crash.\n")


if __name__ == "__main__":
    ft_first_exception()
