def ft_count_harvest_iterative() -> None:
    count: str = input("Days until harvest: ")
    for i in range(int(count)):
        print("Day", i + 1)
    print("Harvest time!")

ft_count_harvest_iterative()