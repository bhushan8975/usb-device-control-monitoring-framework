import wmi
import time

from authorization import is_authorized
from logger import write_log

c = wmi.WMI()

print("USB Monitoring Started...\n")

connected_devices = []

while True:

    current_devices = []

    try:

        for usb in c.Win32_USBHub():

            device_name = usb.Name
            device_id = usb.DeviceID
            pnp_id = usb.PNPDeviceID

            current_devices.append(device_name)

            if device_name not in connected_devices:

                write_log(
                    f"[CONNECTED] Name={device_name} | DeviceID={device_id} | PNP_ID={pnp_id}"
                )

                if is_authorized(device_name):

                    write_log(
                        f"[AUTHORIZED] Name={device_name} | DeviceID={device_id}"
                    )

                else:

                    write_log(
                        f"[BLOCKED / UNAUTHORIZED] Name={device_name} | DeviceID={device_id}"
                    )

        for old_device in connected_devices:

            if old_device not in current_devices:

                write_log(f"[REMOVED] {old_device}")

        connected_devices = current_devices

    except Exception as e:

        write_log(f"[ERROR] {str(e)}")

    time.sleep(3)