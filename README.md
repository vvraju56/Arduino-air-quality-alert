# Air Quality Alert System

An IoT project for detecting dangerous air quality and making automatic phone calls via Twilio.

## Components

- **Arduino** (Mega/Uno)
- **MQ-135 Air Quality Sensor**

## Hardware Setup

| Pin | Component |
|-----|-----------|
| A0  | MQ-135 Sensor |

## Connection Diagram

```
┌─────────────┐         ┌─────────────┐
│   Arduino   │────────▶│   MQ-135    │
│    Mega     │         │   Air       │
│             │         │  Quality    │
│  Pin A0 ────┤         │  Sensor     │
└──────┬──────┘         └─────────────┘
       │
       ▼ USB
┌─────────────┐
│     PC      │
│  (Python    │
│  Script)    │
│             │
│  Twilio     │
│  (Call)     │
└─────────────┘
```

## Data Flow

```
┌──────────────┐     ┌──────────────┐     ┌──────────────┐
│   MQ-135     │────▶│   Arduino    │────▶│     PC       │
│   Sensor     │     │   (A0 Pin)  │     │  (COM Port)  │
└──────────────┘     └──────────────┘     └──────┬───────┘
                                                  │
                    ┌──────────────┐              │
                    │   Twilio     │◀─────────────┘
                    │ (Call Alert) │
                    └──────────────┘
```

## Files

- `air-quality-sensor.ino` - Arduino sketch
- `air-quality-alert.py` - Python receiver (makes call on "DANGER")

## Python Requirements

```bash
pip install pyserial twilio
```

## Configuration

Edit `air-quality-alert.py` and replace placeholder credentials:

```python
TWILIO_ACCOUNT_SID = 'YOUR_ACCOUNT_SID'
TWILIO_AUTH_TOKEN = 'YOUR_AUTH_TOKEN'
TWILIO_PHONE_NUMBER = '+1234567890'
TARGET_PHONE_NUMBER = '+1234567890'
ARDUINO_PORT = 'COM3'
```

## How to Get Twilio Credentials

### Step 1: Create Twilio Account
1. Go to [twilio.com](https://www.twilio.com) and sign up
2. Verify your email and phone number

### Step 2: Get Your Credentials
1. Log in to [console.twilio.com](https://console.twilio.com)
2. Find your **Account SID** on the dashboard
3. Create an **Auth Token** (or use existing one)

### Step 3: Get a Phone Number
1. Go to **Phone Numbers** → **Manage** → **Buy a number**
2. Search for available numbers
3. Purchase a number

### Step 4: Verify Caller ID
- Free trial accounts can only call verified phone numbers
- Add your number in **Verified Caller IDs** section

## Usage

1. Upload `air-quality-sensor.ino` to Arduino
2. Run `air-quality-alert.py` on PC
3. Connect Arduino via USB (COM3)
4. When air quality > 300, Arduino sends "DANGER"
5. Python script triggers Twilio call

## Output

```
Air Quality Monitor Ready
Dangerous air quality detected!
Call SID: CAxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
```
