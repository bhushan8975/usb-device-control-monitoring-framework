import os
import time
from logger import write_log

WATCH_FOLDER = r"D:\vs\USB_Device_Framework\logs"

previous_files = {}

print("File Auditing Started...\n")

while True:

    try:

        current_files = {}

        if not os.path.exists(WATCH_FOLDER):
            os.makedirs(WATCH_FOLDER)

        for file in os.listdir(WATCH_FOLDER):

            file_path = os.path.join(WATCH_FOLDER, file)

            if os.path.isfile(file_path):
                current_files[file] = os.path.getmtime(file_path)

        for file in current_files:
            if file not in previous_files:
                write_log(f"[FILE CREATED] {file}")

        for file in current_files:
            if file in previous_files:
                if current_files[file] != previous_files[file]:
                    write_log(f"[FILE MODIFIED] {file}")

        for file in previous_files:
            if file not in current_files:
                write_log(f"[FILE DELETED] {file}")

        previous_files = current_files

        time.sleep(5)

    except Exception as error:

        write_log(f"[ERROR] {error}")
        time.sleep(5)