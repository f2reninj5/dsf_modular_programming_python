import re

user_actions = {}
login_counts = {}

filename = "logs.txt"

try:
    file = open(filename, "r")
except:
    print("Error: could not open file")
    exit()


def parse_timestamp(timestamp: str) -> str | None:
    regex = r"\d{4}-\d{2}-\d{2} \d{2}:\d{2}"
    return re.fullmatch(regex, timestamp)


for line in file:
    line = line.strip()

    if not "|" in line:
        continue

    parts = line.split("|")

    if len(parts) != 3:
        continue

    username = parts[0].strip()
    action = parts[1].strip()
    timestamp = parts[2].strip()

    # Username normalisation
    username = username.lower().replace(" ", "")

    # Timestamp validation
    timestamp = parse_timestamp(timestamp)
    if timestamp is None:
        continue

    # Track actions
    if username not in user_actions:
        user_actions[username] = []

    user_actions[username].append(action)

    # Track logins separately
    if action == "LOGIN":
        if username not in login_counts:
            login_counts[username] = 0
        login_counts[username] += 1

file.close()

# Analyse results
suspicious_users = []

for user in login_counts:
    if login_counts[user] > 3:
        suspicious_users.append(user)

# Output summary
print("Suspicious users:", suspicious_users)

# Action breakdown
for user in sorted(user_actions):
    actions = user_actions[user]
    download_count = 0
    upload_count = 0

    for a in actions:
        if a == "DOWNLOAD":
            download_count += 1
        elif a == "UPLOAD":
            upload_count += 1

    print(
        (user + ":").ljust(10),
        str(download_count) + "↓",
        str(upload_count) + "↑",
    )
