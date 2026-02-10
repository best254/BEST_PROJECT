import subprocess
import time

def notify():
    # Toast message
    subprocess.run(["termux-toast", "Super App reminder! 😎"])
    # Vibrate phone
    subprocess.run(["termux-vibrate", "-d", "500"])

# Example: vibrate 3 times with 1-second pause
for _ in range(3):
    notify()
    time.sleep(1)
