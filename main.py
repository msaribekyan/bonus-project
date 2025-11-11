import time

# User input validation
while True:
    input_str = input("Instert time to count down (h:m:s): ")

    arr = input_str.split(":")
    if len(arr) == 3:
        try:
            hour = int(arr[0])
            minute = int(arr[1])
            second = int(arr[2])

            if hour >= 0 and minute >= 0 and minute < 60 and second >= 0 and second < 60:
                break
        except:
            pass
    print("Invalid format, try again")

# Countdown
while True:
    print(f"{hour:02d}:{minute:02d}:{second:02d}")
    time.sleep(1)
    second = second - 1
    if second < 0:
        second = 59
        minute = minute - 1

        if minute < 0:
            minute = 59
            hour = hour - 1

            if hour < 0:
                break
