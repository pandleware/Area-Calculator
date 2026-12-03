import math

def read_positive_number(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value > 0:
                return value
            print("  The value must be greater than zero ")
        except ValueError:
            print("  Enter a valid number ")

def calculate_square():
    side = read_positive_number("  Enter side length: ")
    return side ** 2

def calculate_rectangle():
    length = read_positive_number("  Enter length: ")
    width = read_positive_number("  Enter width: ")
    return length * width

def calculate_triangle():
    print("  Enter base and height:")
    base = read_positive_number("  Base: ")
    height = read_positive_number("  Height: ")
    return 0.5 * base * height

def calculate_circle():
    radius = read_positive_number("  Enter radius: ")
    return math.pi * radius ** 2

def calculate_trapezoid():
    a = read_positive_number("  Enter length of base 1: ")
    b = read_positive_number("  Enter length of base 2: ")
    height = read_positive_number("  Enter height: ")
    return 0.5 * (a + b) * height

def calculate_parallelogram():
    base = read_positive_number("  Enter base: ")
    height = read_positive_number("  Enter height: ")
    return base * height

def calculate_ellipse():
    a = read_positive_number("  Enter semi-major axis (a): ")
    b = read_positive_number("  Enter semi-minor axis (b): ")
    return math.pi * a * b

def calculate_rhombus():
    d1 = read_positive_number("  Enter diagonal 1: ")
    d2 = read_positive_number("  Enter diagonal 2: ")
    return 0.5 * d1 * d2

def calculate_regular_polygon():
    while True:
        try:
            sides = int(input("  Enter number of sides: "))
            if sides >= 3:
                break
            print("  A polygon must have at least 3 sides ")
        except ValueError:
            print("  Enter a whole number ")

    length = read_positive_number("  Enter side length: ")
    return (sides * length ** 2) / (4 * math.tan(math.pi / sides))

SHAPES = {
    "1": ("Square",           calculate_square),
    "2": ("Rectangle",        calculate_rectangle),
    "3": ("Triangle",         calculate_triangle),
    "4": ("Circle",           calculate_circle),
    "5": ("Trapezoid",        calculate_trapezoid),
    "6": ("Parallelogram",    calculate_parallelogram),
    "7": ("Ellipse",          calculate_ellipse),
    "8": ("Rhombus",          calculate_rhombus),
    "9": ("Regular Polygon",  calculate_regular_polygon),
}

def print_menu():
    print("\n" + "=" * 40)
    print("               calculator")
    print("=" * 40)
    for key, (name, _) in SHAPES.items():
        print(f"  {key}. {name}")
    print("  0. Exit")
    print("-" * 40)

def main():
    print("\nArea Calculator")
    print("Choose a shape from the menu")

    while True:
        print_menu()
        choice = input("Choose a shape (0-9): ").strip()

        if choice == "0":
            print("\nokay\n")
            break

        if choice not in SHAPES:
            print("\n  Enter a number from 0 to 9")
            continue

        name, calc_func = SHAPES[choice]
        print(f"\n--- {name} ---")
        try:
            area = calc_func()
            formatted_area = f"{area:.4f}".rstrip("0").rstrip(".")
            print(f"\n  Area of {name} = {formatted_area} square units")
        except (ValueError, OverflowError):
            print("\n try again ")

if __name__ == "__main__":
    main()