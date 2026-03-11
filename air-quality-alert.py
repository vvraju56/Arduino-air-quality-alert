import serial
from twilio.rest import Client
import time

# Twilio credentials (replace with your own)
TWILIO_ACCOUNT_SID = "YOUR_ACCOUNT_SID"
TWILIO_AUTH_TOKEN = "YOUR_AUTH_TOKEN"
TWILIO_PHONE_NUMBER = "+1234567890"
TARGET_PHONE_NUMBER = "+1234567890"

# Arduino port (update to your port)
ARDUINO_PORT = "COM3"

# Initialize Twilio client
client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)

# Initialize serial connection to Arduino
arduino = serial.Serial(ARDUINO_PORT, 9600)
time.sleep(2)  # Wait for the serial connection to initialize


def make_call():
    """Function to make a call when air quality is dangerous."""
    call = client.calls.create(
        to=TARGET_PHONE_NUMBER,
        from_=TWILIO_PHONE_NUMBER,
        url="http://demo.twilio.com/docs/voice.xml",  # URL to trigger the voice message
    )
    print(f"Call SID: {call.sid}")


while True:
    if arduino.in_waiting > 0:
        data = arduino.readline().decode("utf-8").strip()  # Read data from Arduino

        if data == "DANGER":
            print("Dangerous air quality detected!")
            make_call()  # Make a call using Twilio
        else:
            print("Air quality is safe.")

    time.sleep(1)  # Check every second
