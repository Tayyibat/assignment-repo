import os
from datetime import datetime, timedelta

class DuplicateVisitorError(Exception):
    """Raised when the same visitor tries to log in consecutively."""
    pass

def log_visitor(name, filename="visitors.txt"):
    now = datetime.now()

    if os.path.exists(filename):
        with open(filename, "r") as file:
            lines = file.readlines()
            if lines:
                last_line = lines[-1].strip()
                try:
                    last_name, last_time_str = last_line.rsplit(" - ", 1)
                    last_time = datetime.strptime(last_time_str, "%Y-%m-%d %H:%M:%S")

                    if name == last_name:
                        raise DuplicateVisitorError(f"{name} already logged in last.")

                    if now - last_time < timedelta(minutes=5):
                        wait_time = timedelta(minutes=5) - (now - last_time)
                        print(f"Please wait {int(wait_time.total_seconds() // 60)} minutes and {int(wait_time.total_seconds() % 60)} seconds before the next visitor can log in.")
                        return
                except ValueError:
                    print("Warning: Last log entry is malformed. Proceeding with new entry.")
    
    with open(filename, "a") as file:
        file.write(f"{name} - {now.strftime('%Y-%m-%d %H:%M:%S')}\n")
        print(f"Visitor {name} logged at {now.strftime('%Y-%m-%d %H:%M:%S')}")

if __name__ == "__main__":
    visitor_name = input("Enter your name: ").strip()
    try:
        log_visitor(visitor_name)
    except DuplicateVisitorError as e:
        print(f"Error: {e}")
# Tayyibat's Assignment
