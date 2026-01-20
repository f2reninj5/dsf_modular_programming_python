import re

actions = {"LOGIN", "DOWNLOAD", "UPLOAD"}


def parse_username(part: str) -> str:
    return part.replace(" ", "").lower()


def parse_timestamp(part: str) -> str | None:
    part = part.strip()
    if re.fullmatch(r"\d{4}-\d{2}-\d{2} \d{2}:\d{2}", part):
        return part
    else:
        return None


def parse_action(part: str) -> str | None:
    part = part.strip().upper()
    if part in actions:
        return part
    else:
        return None


class Log:
    def __init__(self, username: str, action: str, timestamp: str) -> None:
        self.username = username
        self.action = action
        self.timestamp = timestamp


def parse_line(line: str) -> Log | None:
    line = line.strip()
    parts = line.split("|")

    if len(parts) != 3:
        return None

    username = parse_username(parts[0])
    action = parse_action(parts[1])
    timestamp = parse_timestamp(parts[2])

    if timestamp is None or action is None:
        return None

    return Log(username, action, timestamp)


user_actions = {}
login_counts = {}

filename = "logs.txt"
file = open(filename, "r")


for line in file:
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
