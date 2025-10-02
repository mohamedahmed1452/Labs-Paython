from datetime import datetime

#    - Ask user for a date (YYYY-MM-DD).
#    - Calculate how many days remain until that date.
#    - If it is in the past, print "This date has already passed."
#    - Otherwise, save the reminder into "reminders.txt" in format:
#         "{date} -> {days_left} days left"
#    - Append multiple reminders without overwriting.

def datetime_reminder():
    try:
        value = input("Enter a date (YYYY-MM-DD): ")
        userDate = datetime.strptime(value, "%Y-%m-%d")
        nowDate = datetime.today()
        remaining = (userDate - nowDate).days

        if remaining > 0:
            with open("task3/reminder.txt", "a") as file:
                file.write(f"{userDate.date()} -> {remaining} days left\n") 
                print(userDate)
            print("Reminder is now saved.")
        else:
            print("The date has already passed.")
    except ValueError:
        print("Invalid input.")
if __name__ == "__main__":
    datetime_reminder()