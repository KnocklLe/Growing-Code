def ft_water_reminder() -> None:
    water: str = input("Days since last watering: ")
    if(int(water, 10) > 2):
        print("Water the plants!")
    else:
        print("Plants are fine")

ft_water_reminder()