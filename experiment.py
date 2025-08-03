import json
import os

users = [
    {
        "name": "Srestho",
        "age": 16
    }
]

# Write the users data into users.json
with open("/storage/emulated/0/codes/Backend/projects2.0/users.json", "w") as f:
    json.dump(users, f, indent=4)  # indent=4 makes it pretty

# Read and print the data
with open("users.json", "r") as f:
    print(f.read())

print(os.getcwd())
print(os.listdir())

"""
/storage/emulated/0/codes/Backend/projects2.0
['login_page2.0.py', 'users.json', 'experiment.py']

[Program finished]
"""