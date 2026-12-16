def ft_plot_area() -> None:
    length: str = input("Enter length: ")
    width: str = input("Enter width: ")
    plot: int = int(width) * int(length)
    print("Plot area:", plot)

ft_plot_area()