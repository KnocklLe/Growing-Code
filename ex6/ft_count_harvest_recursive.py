def ft_count_harvest_recursive():
    count = input("Days until harvest: ")
    helper(int(count), 1)
    print("Harvest time!")


def helper(nb, index):
    if (index <= nb):
        print("Day ", index)
        return helper(nb, index + 1)

ft_count_harvest_recursive()