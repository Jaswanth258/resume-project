import random
import datetime

levels = ["INFO", "ERROR", "DEBUG", "WARN"]
messages = [
    "User logged in",
    "Database connection failed",
    "Fetching user data",
    "Timeout occurred",
    "Disk space low",
    "Request processed successfully"
]

def generate_logs(filename, count):
    with open(filename, "w") as f:
        for _ in range(count):
            level = random.choice(levels)
            msg = random.choice(messages)
            timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            f.write(f"{timestamp} [{level}] {msg}\n")

if __name__ == "__main__":
    generate_logs("data/sample.log", 100000)
    print("Generated 100,000 log lines in data/sample.log")
