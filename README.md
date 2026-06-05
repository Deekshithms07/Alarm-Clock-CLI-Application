# Alarm Clock CLI Application

## Project Overview

This project is a Python-based Command Line Interface (CLI) Alarm Clock application developed as part of a software engineering assessment. The application allows users to set, view, delete, and monitor alarms through a simple menu-driven interface.

The goal of this project was to build a functional alarm clock without using a web interface, database, or external frameworks while demonstrating software design, implementation, testing, and engineering decision-making.

---
## Features

### 1. Set Alarm

Users can create alarms using the 24-hour HH:MM format.

Example:

19:45

### 2. View Alarms

Displays all currently active alarms.

### 3. Delete Alarm

Allows users to remove an alarm from the active alarm list.

### 4. Alarm Monitoring

Continuously checks the current system time and compares it with the stored alarms.

### 5. Alarm Notification

When the current time matches an alarm:

* A notification message is displayed.
* A terminal beep sound is triggered.
* The alarm is automatically removed after activation.

### 6. Input Validation

Validates time input using Python's datetime module to ensure the correct HH:MM format.

---

## Technologies Used

* Python 3
* datetime module
* time module

No external libraries or frameworks were used.

---

## Project Structure

alarm-clock-cli/

├── main.py

├── planning.md

└── README.md

---

## Design Decisions

### Why CLI?

The assignment specifically required a Command Line Interface application. A CLI implementation keeps the solution lightweight and focused on functionality.

### Why In-Memory Storage?

To keep the implementation simple and aligned with the assignment requirements, alarms are stored in memory using a Python list.

Example:

alarms = ["07:00", "08:30"]

### Why a Menu-Driven Approach?

A menu-based interface provides:

* Better usability
* Clear navigation
* Easier testing
* Simpler maintenance

---

## Requirements Analysis

### Functional Requirements

* Set alarms
* View alarms
* Delete alarms
* Trigger alarms at the specified time
* Exit the application safely

### Non-Functional Requirements

* CLI only
* No web UI
* No database
* Easy to use
* Lightweight implementation

---

## Implementation Plan

### Phase 1

* Define requirements
* Create project structure
* Design application flow

### Phase 2

* Implement menu system
* Implement alarm creation

### Phase 3

* Implement alarm viewing
* Implement alarm deletion

### Phase 4

* Implement alarm monitoring
* Add notification functionality

### Phase 5

* Testing and validation

---

## How to Run

### Prerequisites

* Python 3.x installed

### Run Application

Open a terminal inside the project folder and execute:

python main.py

---

## Sample Usage

===== ALARM CLOCK =====

1. Set Alarm
2. View Alarms
3. Delete Alarm
4. Start Monitoring
5. Exit

Choose an option:

---

## Testing Performed

### Test Case 1: Set Alarm

Input:
19:45

Expected Result:
Alarm stored successfully.

Status:
Passed

### Test Case 2: View Alarms

Expected Result:
Display all active alarms.

Status:
Passed

### Test Case 3: Delete Alarm

Expected Result:
Selected alarm removed.

Status:
Passed

### Test Case 4: Alarm Trigger

Expected Result:
Alarm notification displayed at scheduled time.

Status:
Passed

### Test Case 5: Invalid Input

Input:
25:99

Expected Result:
Validation error message displayed.

Status:
Passed

---

## Future Improvements

* Snooze functionality
* Recurring daily alarms
* Persistent storage using JSON
* Custom alarm sounds
* Multiple alarm categories
* Alarm labels and descriptions

---

## AI-Assisted Development

AI tools were used during development for:

* Requirement refinement
* Design discussion
* Implementation planning
* Code review
* Testing guidance
* Documentation generation

The final implementation was reviewed, tested, and validated before submission.

---

## Author

Deekshith 

BE in Artificial Intelligence & Data Science

SDM Institute of Technology
