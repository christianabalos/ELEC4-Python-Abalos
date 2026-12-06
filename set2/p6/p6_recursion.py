# Name: Abalos, Christian James S.
# Section: IV-BSIT-C
# Activity: P6 - Recursion Toolkit
# Date: December 6, 2026


# Base case: n is 0 or 1.
# Recursive call: factorial(n - 1).
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)


# Base case: n is 0 or 1.
# Recursive call: fibonacci(n - 1) and fibonacci(n - 2).
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


# Base case: n is 0.
# Recursive call: sum_numbers(n - 1).
def sum_numbers(n):
    if n == 0:
        return 0
    return n + sum_numbers(n - 1)


# Base case: list is empty or target is found.
# Recursive call: search the remaining items.
def search(items, target):
    if not items:
        return False

    if items[0] == target:
        return True

    return search(items[1:], target)


# Main menu
def main():
    while True:
        print("\n===== RECURSION TOOLKIT =====")
        print("Name: Abalos, Christian James S.")
        print("1. Factorial")
        print("2. Fibonacci")
        print("3. Sum of Numbers")
        print("4. Recursive Search")
        print("5. Exit")

        choice = input("Choose an option (1-5): ")

        try:
            if choice in ("1", "2", "3"):
                n = int(input("Enter a number (0-30): "))

                if not 0 <= n <= 30:
                    print("Please enter a number from 0 to 30.")
                    continue

                if choice == "1":
                    print(f"Factorial: {factorial(n)}")

                elif choice == "2":
                    print(f"Fibonacci({n}): {fibonacci(n)}")
                    print("Fibonacci Sequence:",
                          [fibonacci(i) for i in range(n)])

                elif choice == "3":
                    print(f"Sum: {sum_numbers(n)}")

            elif choice == "4":
                items = input("Enter numbers separated by spaces: ")
                items = list(map(int, items.split()))
                target = int(input("Enter number to search: "))

                print(f"Search Result: {search(items, target)}")

            elif choice == "5":
                print("Thank you for using the program!")
                break

            else:
                print("Invalid choice! Please try again.")

        except ValueError:
            print("Invalid input! Enter a whole number.")


if __name__ == "__main__":
    main()
