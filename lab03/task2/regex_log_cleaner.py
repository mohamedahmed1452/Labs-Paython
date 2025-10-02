import re
#    - Create a file called "access.log" with 10 fake log lines
#      (mix valid emails and invalid strings).
#    - Use regex to extract all valid emails.
#    - Save them into "valid_emails.txt".
#    - Print how many unique emails were found.

def regex_log_cleaner():
    with open("task2/access.log", "r") as f:
        content = f.read()
    email_pattern = r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"
    validEmails = re.findall(email_pattern, content)

    with open("task2/valid_emails.txt", "w") as f:
        for email in validEmails:
            f.write(email + "\n")

    print(f"There are {len(set(validEmails))} unique valid emails")

if __name__ == "__main__":
    regex_log_cleaner()
