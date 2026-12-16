import re

# Step 1: Sample file create cheddam
with open("input.txt", "w") as f:
    f.write("Hi, naa email sireesha@gmail.com, friend email sindu@yahoo.com, office info@codealpha.tech")

# Step 2: Emails ni automatic ga extract chey
with open("input.txt", "r") as f:
    text = f.read()

emails = re.findall(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", text)

# Step 3: Vere file lo save chey
with open("emails.txt", "w") as f:
    for email in emails:
        f.write(email + "\n")

print("Emails found:", emails)
print("Task Automation Done! emails.txt lo save ayyayi!")
