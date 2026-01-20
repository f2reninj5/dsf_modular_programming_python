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


def parse_file(filename: str) -> dict[str, list[Log]]:
    file = open(filename, "r")
    logs = {}

    for line in file:
        log = parse_line(line)

        if log is None:
            continue

        if log.username not in logs:
            logs[log.username] = []

        logs[log.username].append(log)

    file.close()

    return logs


def main() -> None:
    logs = parse_file("logs.txt")

    suspicious_users = [
        username
        for username, log in logs.items()
        if len([log for log in logs[username] if log.action == "LOGIN"]) > 3
    ]

    print("Suspicious users:", suspicious_users)

    for username in sorted(logs.keys()):
        download_count = len(
            [log for log in logs[username] if log.action == "DOWNLOAD"]
        )
        upload_count = len([log for log in logs[username] if log.action == "UPLOAD"])

        print(f"{username + ":":<10} {download_count}↓ {upload_count}↑")


if __name__ == "__main__":
    main()
