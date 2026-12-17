import re


with open("input.txt", "w") as f:
    f.write("Hi, naa email sireesha@gmail.com, friend email sindu@yahoo.com, office info@codealpha.tech")


with open("input.txt", "r") as f:
    text = f.read()

emails = re.findall(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", text)


with open("emails.txt", "w") as f:
    for email in emails:
        f.write(email + "\n")

print("Emails found:", emails)
print("Task Automation has  Done! emails have saved!")
