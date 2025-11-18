import RPi.GPIO as GPIO
import time

GPIO_PIR = 7
CURRENT_STATE = GPIO.LOW
PREVIOUS_STATE = GPIO.LOW

GPIO.setmode(GPIO.BCM)
GPIO.setup(GPIO_PIR, GPIO.IN)

print("PIR Module Test (CTRL-C to exit)")

try:
    print("Waiting for PIR to settle...")

    while GPIO.input(GPIO_PIR) == GPIO.HIGH:
        CURRENT_STATE = GPIO.LOW

    print("Ready")

    while True:

        CURRENT_STATE = GPIO.input(GPIO_PIR)

        if CURRENT_STATE == GPIO.HIGH and PREVIOUS_STATE == GPIO.LOW:
            print("Motion detected!")
            start_time = time.time()
            PREVIOUS_STATE = GPIO.HIGH

        elif CURRENT_STATE == GPIO.LOW and PREVIOUS_STATE == GPIO.HIGH:
            end_time = time.time()
            duration = end_time - start_time
            print(f"Duration of motion: {duration:.2f} seconds")
            print("Ready")
            PREVIOUS_STATE = GPIO.LOW

        # Wait for 100 milliseconds
        time.sleep(0.1)

except KeyboardInterrupt:
    print("Exiting program")
    GPIO.cleanup()
