# Alarm Clock CLI Application

## Project Overview

Build a command-line Alarm Clock application using Python. The application allows users to create, view, and manage alarms through a simple CLI interface.

## Requirements

### Functional Requirements

1. Set an alarm using HH:MM format.
2. View all active alarms.
3. Delete an existing alarm.
4. Trigger an alert when the alarm time is reached.
5. Exit the application safely.

### Non-Functional Requirements

1. CLI only (no GUI or web interface).
2. No database.
3. Easy to use and lightweight.
4. Use Python standard libraries where possible.

## Design Decisions

### Architecture

* Menu-driven command-line application.
* Alarms stored in memory using a Python list.
* Modular functions for each feature.

### Data Structure

* List to store alarm times.
* Example:
  alarms = ["07:00", "08:30"]

## Implementation Plan

### Phase 1

* Create project structure.
* Build menu system.

### Phase 2

* Implement Set Alarm feature.
* Implement View Alarms feature.

### Phase 3

* Implement Delete Alarm feature.
* Implement Alarm Monitoring feature.

### Phase 4

* Test application.
* Fix bugs and improve usability.

## Testing Strategy

1. Verify alarm creation.
2. Verify viewing alarms.
3. Verify alarm deletion.
4. Verify alarm triggers at the correct time.
5. Verify invalid inputs are handled properly.

## Future Improvements

1. Snooze functionality.
2. Recurring daily alarms.
3. Save alarms using JSON file storage.
4. Custom alarm sounds.
5. Multiple alarm categories.
