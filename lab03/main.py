from task1.math_automation import math_automation
from task2.regex_log_cleaner import regex_log_cleaner
from task3.datetime_reminder import datetime_reminder
from task4.product_data_transformer import product_data_transformer
from task5.os_file_manager import os_file_manager
from task6.random_data_generator import random_data_generator


def main():
    while True:
        print("Task Menu")
        print("1. Math Automation")
        print("2. Regex Log Cleaner")
        print("3. Datetime Reminder Script")
        print("4. Product Data Transformer")
        print("5. OS File Manager")
        print("6. Random Data Generator")
        print("0. Exit")

        choice = input("Select a task number to execute: ").strip()

        if choice == "0":
            print("Exiting...")
            break
        elif choice == "1":
            math_automation()
        elif choice == "2":
            regex_log_cleaner()
        elif choice == "3":
            datetime_reminder()
        elif choice == "4":
            product_data_transformer()
        elif choice == "5":
            os_file_manager()
        elif choice == "6":
            random_data_generator()
        elif choice == "7":
            random_data_generator()
        else:
            print("Invalid choice try again.")

if __name__ == "__main__":
    main()


