def ft_plant_age() -> None:
    plantage: str = input("Enter plant age in days: ")
    if (int(plantage) > 60):
        print("Plant is ready to harvest !")
    else:
        print("Plant needs more time to grow !")

ft_plant_age()