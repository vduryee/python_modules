def count_days(day, total_days):
    if day > total_days:
        print("Harvest time!")
        return

    print("Day " + str(day))
    count_days(day + 1, total_days)


def ft_count_harvest_recursive():
    total_days = int(input("Days until harvest: "))
    count_days(1, total_days)
