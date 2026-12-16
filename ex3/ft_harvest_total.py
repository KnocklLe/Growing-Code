def ft_harvest_total() -> None:
    firstday: str = input("Day 1 harvest: ")
    secday: str = input("Day 2 harvest: ")
    thridday: str = input("Day 3 harvest: ")
    total: int = int(firstday, 10) + int(secday, 10) + int(thridday, 10)
    print("Total harvest:", total)

ft_harvest_total()