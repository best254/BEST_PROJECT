import subprocess
import time
import schedule

# Function to vibrate phone
def vibrate(duration_ms=500):
    subprocess.run(["termux-vibrate", "-d", str(duration_ms)])

# Vibrate 3 times immediately
for _ in range(3):
    vibrate(700)
    time.sleep(1)

# Optional: vibrate every hour
# schedule.every().hour.do(vibrate, duration_ms=1000)
# while True:
#     schedule.run_pending()
#     time.sleep(10)
