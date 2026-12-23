def pr_red(s: str) -> None: print("\033[91m{}\033[00m\n".format(s))
def pr_green(s: str) -> None: print("\033[92m{}\033[00m\n".format(s))
def pr_yellow(s: str) -> None: print("\033[93m{}\033[00m\n".format(s))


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
    except ValueError as error:
        pr_red(f"Caught input_temperature error: {error}")
    except Exception:
        if (int(temp_str) > 40):
            pr_red(
                f"Caught input_temperature error: {temp_str}°C is too hot "
                f"for the plants (max 40°C)"
            )
        elif (int(temp_str) < 0):
            pr_red(
                f"Caught input_temperature error: {temp_str}°C is too cold "
                f"for the plants (min 0°C)"
            )

    else:
        pr_green(f"Temperature is now {temp}°C")


def ft_raise_exception() -> None:
    print("=== Garden Temperature Checker ===\n")
    test_temperature("25")
    test_temperature("abc")
    test_temperature("100")
    test_temperature("-50")
    pr_green("All tests completed - program didn't crash.")


if __name__ == "__main__":
    ft_raise_exception()
