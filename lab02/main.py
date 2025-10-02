#   Rules:
#         - Everything must be written inside functions.
#         - The file should run as a script.
#         - When the script starts, the user must see a menu of numbered scenarios  (1: List order, 2: Pepole with favorite color , .....).
#         - The user chooses a number, and the program runs the corresponding function.
#         - Each task should only run when chosen from the menu.
#         - At ANY stage: if the user enters invalid input, the program must:
#               * Show an error message
#               * Display what valid input looks like
#               * Let the user try again (do not crash or exit)

#     Tasks:
#     ------

#     1 - Ask the user to enter 5 numbers.
#         Store them, then display them in ascending order and descending order.
import random


def list_order():
    numbers = []
    print("Enter 5 numbers:")
    for i in range(5):
        while True:
            try:
                num = int(input(f"Number {i + 1}: "))
                break
            except ValueError:
                print("Please enter a valid integer number.")
        numbers.append(num)
    sortedAsce = sorted(numbers)
    sortedDsce = sorted(numbers, reverse=True)
    print("Ascending :", sortedAsce)
    print("Descending :", sortedDsce)


#     2 - Write a function that takes two numbers: (length, start).
#         Generate a sequence of numbers with the given length,
#         starting from the given start number and increasing by one each time.
#         Print the result.
def sequence():
    while True:
        try:
            length = int(input("Length: "))
            break
        except ValueError:
            print("Please enter a valid Length.")
    while True:
        try:
            start = int(input("Enter start number: "))
            break
        except ValueError:
            print("Please enter a valid start number.")
    sequence = []
    for i in range(length):
        sequence.append(start + i)

    print("sequence:", sequence)


#     3 - Keep asking the user for numbers until they type "done".
#         When finished, print:
#             * The total of all numbers entered
#             * The count of valid entries
#             * The average
#         If the user enters something invalid, show an error and continue.
def total_count_average():
    numbers = []

    while True:
        try:
            value = input('Enter numbers (type "done" to finish):')
            if value.lower() == "done":
                break
            else:
                num = float(value)
                numbers.append(num)
        except ValueError:
            print("Invalid input! Please enter a number or 'done'.")

    if numbers:
        print(numbers)
        total = sum(numbers)
        count = len(numbers)
        average = total / count
        print(f"Total: {total}, Count: {count}, Average: {average:.2f}")
    else:
        print("No valid numbers entered.")


#     4 - Ask the user to enter a list of numbers.
#         Remove any duplicates, sort the result, and display it.
def remove_duplicates():
    while True:
        try:
            values = input("Enter numbers separated by spaces: ")
            numbers = list(map(float, values))
            break
        except ValueError:
            print("Invalid input! Please enter only numbers.")

    unique_sorted = sorted(set(numbers))
    print("list sorted and Without duplicates:", unique_sorted)


#     6 - Ask the user to enter a sentence.
#         Count how many times each word appears in the sentence
#         and display the result.
def word_count():
    sentence = input("Enter a sentence: ")
    words = sentence.split()
    counts = {}
    for word in words:
        word = word.lower()
        if word in counts:
            counts[word] += 1
        else:
            counts[word] = 1
    print("Word counts:", counts)


#     7 - Create a small gradebook system:
#         - The user enters 5 students names and their scores.
#         - At the end, show:
#             * The highest score
#             * The lowest score
#             * The average score.


def gradebook():
    students = {}
    for i in range(2):
        name = input(f"Enter name of student {i + 1}: ").strip()
        while True:
            try:
                score = float(input(f"Enter score for {name}: "))
                break
            except ValueError:
                print(" Please enter a valid number for the score.")
        students[name] = score

    scores = list(students.values())
    print(scores)
    print("Highest score:", max(scores))
    print("Lowest score:", min(scores))
    print("Average score:", sum(scores) / len(scores))


#     8 - Write a program that simulates a shopping cart:
#         - The user can add items with a name and a price.
#         - The user can remove items by name.
#         - The user can view all items with their prices.
#         - At the end, display the total cost.


def shopping_cart():
    cart = {}
    while True:
        print("Shopping Cart Menu:")
        print("1. Add item")
        print("2. Remove item")
        print("3. View cart")
        print("4. Checkout")
        choice = input("Choose: ").strip()

        if choice == "1":
            name = input("Item name: ").strip()

            while True:
                try:
                    price = float(input("Item price: "))
                    break
                except ValueError:
                    print("Please enter a valid number for the price.")

            cart[name] = price
            print("this item added successfully")

        elif choice == "2":
            name = input("Item name to remove: ").strip()
            if name in cart:
                del cart[name]
                print("this item added successfully")
            else:
                print("this Item not doesn't exist in cart.")

        elif choice == "3":
            if cart:
                print("Your cart:")
                for item, price in cart.items():
                    print(f"{item}: ${price}")
            else:
                print("Cart is empty.")

        elif choice == "4":
            total = sum(cart.values())
            print("Total cost:", total)
            break

        else:
            print(" Invalid choice! Enter 1, 2, 3, or 4.")


#     9 - Create a number guessing game:
#         - The program randomly selects a number between 1 and 20.
#         - The user keeps guessing until they get it right.
#         - After each guess, show if the guess was too high or too low.
#         - When correct, display the number of attempts.
# """


def guessing_game():
    result = random.randint(1, 20)
    attempts = 0
    print("Guess the number between 1 and 20!")
    while True:
        try:
            guess = int(input("Your guess: "))
        except ValueError:
            print("Invalid input! Please enter an integer between 1 and 20.")
            continue

        attempts += 1

        if guess < result:
            print("Too low!")
        elif guess > result:
            print("Too high!")
        else:
            print(f"Correct! The number : {guess}. Attempts: {attempts}")
            break


def main():
    tasks = {
        "1": list_order,
        "2": sequence,
        "3": total_count_average,
        "4": remove_duplicates,
        "6": word_count,
        "7": gradebook,
        "8": shopping_cart,
        "9": guessing_game,
    }

    while True:
        print("Menu:")
        print("1: List order")
        print("2: Sequence generator")
        print("3: Numbers total, count, average")
        print("4: Remove duplicates")
        print("6: Word count in sentence")
        print("7: Gradebook")
        print("8: Shopping cart")
        print("9: Guessing game")
        print("0: Exit")

        choice = input("Choose a number: ")

        if choice == "0":
            print("Goodbye!")
            break
        elif choice in tasks:
            tasks[choice]()
        else:
            print("Invalid choice! Enter a number from the menu.")


main()
