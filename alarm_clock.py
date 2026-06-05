You can copy these files directly for your mini project.

## 1. `alarm_clock.py`

```python
from datetime import datetime
import time

alarm_time = input("Enter alarm time (HH:MM:SS): ")

print("Alarm set for", alarm_time)

while True:
    current_time = datetime.now().strftime("%H:%M:%S")

    if current_time == alarm_time:
        print("\n⏰ WAKE UP! ALARM RINGING!")
        for i in range(5):
            print("BEEP!")
            time.sleep(1)
        break

    time.sleep(1)
```

---

## 2. `README.md`

```md
# Alarm Clock Using Python

## Project Description
This project is a simple alarm clock application developed using Python. The user enters an alarm time in HH:MM:SS format. The program continuously checks the current system time and triggers an alert when the alarm time is reached.

## Objectives
- To understand time handling in Python.
- To use loops for continuous execution.
- To create a basic real-time application.

## Modules Used
- datetime
- time

## Features
- User can set alarm time.
- Checks current time every second.
- Displays alert message when alarm time matches.

## How to Run
1. Open the Python file.
2. Run the program.
3. Enter the alarm time in HH:MM:SS format.
4. Wait until the alarm time is reached.

## Sample Output

Enter alarm time (HH:MM:SS): 07:00:00

Alarm set for 07:00:00

⏰ WAKE UP! ALARM RINGING!
BEEP!
BEEP!
BEEP!
BEEP!
BEEP!

## Conclusion
This project demonstrates the use of Python loops, time functions, and conditional statements to create a simple alarm clock.
```

---

## 3. Documentation for Submission (Word/PDF)

**Title:** Alarm Clock Using Python

### Introduction

An alarm clock is a useful application that alerts the user at a specified time. This project is developed using Python programming language.

### Aim

To design and implement a simple alarm clock using Python.

### Requirements

* Python 3.x
* Text Editor (VS Code, IDLE, etc.)

### Modules Used

* datetime
* time

### Algorithm

1. Accept alarm time from the user.
2. Continuously check the current system time.
3. Compare current time with alarm time.
4. If both are equal, display an alert message.
5. Stop the program.

### Output

The program displays an alarm message when the specified time is reached.

### Conclusion

The project successfully demonstrates time checking, loops, and alert generation using Python.

This is enough for a **1st-year Python Mini Project** with source code, README, and documentation.
