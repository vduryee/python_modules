def input_temperature(temp_str: str) -> int:
    print(f"Input data is \"{temp_str}\"")
    if 0 <= int(temp_str) <= 40:
        return int(temp_str)
    elif int(temp_str) > 40:
        raise Exception
    else:
        raise Exception


def test_temperature(temp_str: str) -> None:
    try:
        temp = input_temperature(temp_str)
    except ValueError:
        print(
            f"Caught input_temperature error: invalid literal "
            f"for int() with base 10: \"{temp_str}\"\n"
        )
    except Exception:
        if (int(temp_str) > 40):
            print(
                f"Caught input_temperature error: {temp_str}°C is too hot "
                f"for the plants (max 40°C)\n"
            )
        elif (int(temp_str) < 0):
            print(
                f"Caught input_temperature error: {temp_str}°C is too cold "
                f"for the plants (min 0°C)\n"
            )

    else:
        print(f"Temperature is now {temp}°C\n")


def ft_raise_exception():
    print("=== Garden Temperature Checker ===\n")
    test_temperature("25")
    test_temperature("abc")
    test_temperature("100")
    test_temperature("-50")
    print("All tests completed - program didn't crash.\n")


if __name__ == "__main__":
    ft_raise_exception()
