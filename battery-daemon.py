# /// script
# requires-python = ">=3.14"
# dependencies = []
# ///

import time
import subprocess


flag = True
while True:
    battery = int(open("/sys/class/power_supply/BAT0/capacity").read().strip())

    if battery < 5 and flag:
        subprocess.run(["notify-send", "Battery has fallen below 5%"])
        flag = False

    elif battery > 7:
        flag = True

    time.sleep(60)
