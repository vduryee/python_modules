def pr_red(s: str) -> None: print("\033[91m{}\033[00m\n".format(s))
def pr_green(s: str) -> None: print("\033[92m{}\033[00m\n".format(s))
def pr_yellow(s: str) -> None: print("\033[93m{}\033[00m\n".format(s))


def input_temperature(temp_str: str) -> int:
    print(f"Input data is \"{temp_str}\"")
    return int(temp_str)


def test_temperature(temp_str: str) -> None:
    try:
        temp = input_temperature(temp_str)
    except ValueError as error:
        pr_red(f"Caught input_temperature error: {error}")
    else:
        pr_green(f"Temperature is now {temp}°C")


def ft_first_exception() -> None:
    print("=== Garden Temperature ===\n")
    test_temperature("25")
    test_temperature("abc")
    pr_green("All tests completed - program didn't crash.")


if __name__ == "__main__":
    ft_first_exception()
