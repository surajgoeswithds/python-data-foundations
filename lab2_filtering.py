network_users = [
    {"username": "suraj_99", "role": "Admin", "active": True},
    {"username": "alex_tech", "role": "Guest", "active": True},
    {"username": "clara_dev", "role": "Developer", "active": False},
    {"username": "system_bot", "role": "Admin", "active": False}
]

# Drill 1: Write a loop that evaluates the network and prints only the usernames of individuals whose "role" matches "Admin".
for x in network_users:
    if x["role"] == "Admin":
        print(x["username"])

# Drill 2: Write a separate loop that scans the matrix and prints only the usernames of individuals where "active" is equal to True.
for y in network_users:
    if y["active"] == True:
        print(y["username"])