from datetime import datetime
import os

LOG_FILE = "../logs/usb_logs.txt"

def write_log(message):

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    final_message = f"[{timestamp}] {message}\n"

    os.makedirs(os.path.dirname(LOG_FILE), exist_ok=True)

    with open(LOG_FILE, "a", encoding="utf-8") as file:
        file.write(final_message)

    print(final_message.strip())