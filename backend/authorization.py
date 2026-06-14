authorized_devices = [
    "USB Mass Storage Device",
    "SanDisk",
    "Kingston",
    "HP USB"
]

blocked_devices = [
    "Unknown USB",
    "Suspicious Device"
]

def is_authorized(device_name):

    for blocked in blocked_devices:

        if blocked.lower() in device_name.lower():
            return False

    for allowed in authorized_devices:

        if allowed.lower() in device_name.lower():
            return True

    return False