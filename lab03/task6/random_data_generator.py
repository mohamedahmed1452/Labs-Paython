import random
import csv

# 6) Random Data Generator
#    - Ask user how many random numbers to generate.
#    - Save them into "random_numbers.csv" as:
#         index,value
#         1, 42
#         2, 87
#         ...
#    - Print total count and average of the generated numbers.

def random_data_generator():
    count = int(input("How many random numbers to generate: "))
    numbers = []
    for _ in range(count):
        numbers.append(random.randint(1, 100))

    with open("task6/random_numbers.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["index", "value"]) 
        for i, num in enumerate(numbers, start=1):
            writer.writerow([i, num])

    print(f"Generated {count} numbers.")
    print(f"Average value: {sum(numbers)/len(numbers):.2f}")
        
if __name__ == "__main__":
    random_data_generator()