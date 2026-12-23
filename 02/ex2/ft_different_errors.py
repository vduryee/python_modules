def pr_red(s: str) -> None: print("\033[91m{}\033[00m\n".format(s))
def pr_green(s: str) -> None: print("\033[92m{}\033[00m\n".format(s))
def pr_yellow(s: str) -> None: print("\033[93m{}\033[00m\n".format(s))


def garden_operations(operation_number: int) -> None:
    if operation_number == 0:
        value_error = int("abc")
        raise ValueError(value_error)
    elif operation_number == 1:
        div_by_zero = 42 / 0
        raise ZeroDivisionError(div_by_zero)
    elif operation_number == 2:
        wrong_file_path = "/does/not/exist"
        open(wrong_file_path)
        raise FileNotFoundError(wrong_file_path)
    elif operation_number == 3:
        type_error = ("42" + 42)
        raise TypeError(type_error)
    elif operation_number == 4:
        return


def test_error_types() -> None:
    for i in range(5):
        print(f"Testing operation {i}...")
        try:
            garden_operations(i)
        except ValueError as error:
            pr_red(f"Caught ValueError: {error}")
        except ZeroDivisionError as error:
            pr_red(f"Caught ZeroDivisionError: {error}")
        except FileNotFoundError as error:
            pr_red(f"Caught FileNotFoundError: {error}")
        except TypeError as error:
            pr_red(f"Caught TypeError: {error}")
        else:
            pr_green("Operation completed successfully")


def ft_different_errors() -> None:
    print("=== Garden Error Types Demo ===\n")
    test_error_types()
    pr_green("All error types tested successfully!")


if __name__ == "__main__":
    ft_different_errors()
