def ft_count_harvest_recursive() -> None:
    count: str = input("Days until harvest: ")
    helper(int(count), 1)
    print("Harvest time!")


def helper(nb: int, index: int) -> int:
    if (index <= nb):
        print("Day ", index)
        return helper(nb, index + 1)
    return (0)

ft_count_harvest_recursive()