# ================================
#   UNIT CONVERTER
#   by Salvatore — CS50x project
# ================================


def convert_km_to_miles(km):
    return km * 0.621371


def convert_miles_to_km(miles):
    return miles / 0.621371


def convert_kg_to_lb(kg):
    return kg * 2.20462


def convert_lb_to_kg(lb):
    return lb / 2.20462


def convert_celsius_to_fahrenheit(c):
    return (c * 9 / 5) + 32


def convert_fahrenheit_to_celsius(f):
    return (f - 32) * 5 / 9


def convert_euro_to_dollar(eur, rate=1.08):
    return eur * rate


def convert_dollar_to_euro(usd, rate=1.08):
    return usd / rate


def get_number(prompt):
    """Asks the user for a number, handles errors."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("  ⚠️  Enter a valid number!\n")


def show_menu():
    print("\n" + "=" * 40)
    print("       UNIT CONVERTER 🔄")
    print("=" * 40)
    print("  1. Kilometers   →  Miles")
    print("  2. Miles        →  Kilometers")
    print("  3. Kilograms    →  Pounds")
    print("  4. Pounds       →  Kilograms")
    print("  5. Celsius      →  Fahrenheit")
    print("  6. Fahrenheit   →  Celsius")
    print("  7. Euro         →  Dollars")
    print("  8. Dollars      →  Euro")
    print("  0. Exit")
    print("=" * 40)


def main():
    print("\n  Welcome to the Unit Converter!")
    print("  CS50x Project — Pure Python\n")

    while True:
        show_menu()
        choice = input("\n  Choose an option: ").strip()

        if choice == "0":
            print("\n  Goodbye! 👋\n")
            break

        elif choice == "1":
            val = get_number("  Enter kilometers: ")
            result = convert_km_to_miles(val)
            print(f"\n  ✅  {val} km  =  {result:.2f} miles")

        elif choice == "2":
            val = get_number("  Enter miles: ")
            result = convert_miles_to_km(val)
            print(f"\n  ✅  {val} miles  =  {result:.2f} km")

        elif choice == "3":
            val = get_number("  Enter kilograms: ")
            result = convert_kg_to_lb(val)
            print(f"\n  ✅  {val} kg  =  {result:.2f} lb")

        elif choice == "4":
            val = get_number("  Enter pounds: ")
            result = convert_lb_to_kg(val)
            print(f"\n  ✅  {val} lb  =  {result:.2f} kg")

        elif choice == "5":
            val = get_number("  Enter degrees Celsius: ")
            result = convert_celsius_to_fahrenheit(val)
            print(f"\n  ✅  {val}°C  =  {result:.2f}°F")

        elif choice == "6":
            val = get_number("  Enter degrees Fahrenheit: ")
            result = convert_fahrenheit_to_celsius(val)
            print(f"\n  ✅  {val}°F  =  {result:.2f}°C")

        elif choice == "7":
            val = get_number("  Enter euros: ")
            result = convert_euro_to_dollar(val)
            print(f"\n  ✅  €{val}  =  ${result:.2f}  (rate: 1€ = 1.08$)")

        elif choice == "8":
            val = get_number("  Enter dollars: ")
            result = convert_dollar_to_euro(val)
            print(f"\n  ✅  ${val}  =  €{result:.2f}  (rate: 1€ = 1.08$)")

        else:
            print("\n  ❌  Invalid option, try again.")

        input("\n  Press ENTER to continue...")


# Punto di ingresso del programma
if __name__ == "__main__":
    main()
