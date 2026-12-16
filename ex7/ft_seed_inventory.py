

def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    if (unit == "packets"):
        print(seed_type.title() + " seeds:", quantity, unit + " available")
    elif (unit == "grams"):
        print(seed_type.title() + " seeds:", quantity, unit + " total")
    elif (unit == "area"):
        print(seed_type.title() + " seeds: covers", quantity, unit + " square meters")

ft_seed_inventory("tomato", 15, "packets")
ft_seed_inventory("carrot", 8, "grams")
ft_seed_inventory("lecttuce", 12, "area")