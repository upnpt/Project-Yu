from src.calpkg.calculator import add, subtract
from src.game.gamenumber import start_game


def main():

    while True:

        print("\n===== Python Project =====")
        print("1. Calculator")
        print("2. Guess the Number")
        print("3. Exit")

        choice = input("Select: ")

        if choice == "1":

            a = float(input("First number: "))
            b = float(input("Second number: "))

            print(f"Addition: {add(a, b)}")
            print(f"Subtraction: {subtract(a, b)}")

        elif choice == "2":

            start_game()

        elif choice == "3":

            print("Goodbye!")
            break

        else:

            print("Invalid choice.")


if __name__ == "__main__":
    main()