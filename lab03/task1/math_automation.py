import math
from task7.log_time import log_time

# 1) Math Automation
#    - Create a file called "math_report.txt".
#    - Ask the user for multiple numbers (comma-separated).
#    - For each number, calculate:
#         - floor, ceil, square root, area of a circle
#    - Write the results into "math_report.txt".
#    - Confirm file was created and print its content.
@log_time
def math_automation():
    try:
        numbers = list(map(int, input("Enter numbers (comma separated): ").split(",")))
        with open("task1/math_report.txt", "w") as file:
            file.write(f"Numbers Entered: {numbers}\n\n")
            for number in numbers:
                file.write(f"{number}: ")
                file.write(f"Floor: {math.floor(number)}\n")
                file.write(f"Ceil: {math.ceil(number)}\n")
                file.write(f"SQRT: {math.sqrt(number)}\n")
                file.write(f"Radius: {math.pi * math.pow(number,2)}\n")
                file.write("\n")
        print("Math report created successfully!")
    except ValueError:
        print("Invalid input.")
        
if __name__ == "__main__":
    math_automation()
