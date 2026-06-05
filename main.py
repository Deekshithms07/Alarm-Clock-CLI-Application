from datetime import datetime
import time

alarms = []

def set_alarm():
    alarm_time = input("Enter alarm time (HH:MM): ")

    try:
        datetime.strptime(alarm_time, "%H:%M")
        alarms.append(alarm_time)
        print(f"✅ Alarm set for {alarm_time}")
    except ValueError:
        print("❌ Invalid time format. Use HH:MM")

def view_alarms():
    if not alarms:
        print("⚠️ No alarms set.")
    else:
        print("\n📋 Active Alarms:")
        for index, alarm in enumerate(alarms, start=1):
            print(f"{index}. ⏰ {alarm}")

def delete_alarm():
    view_alarms()

    if alarms:
        try:
            index = int(input("Enter alarm number to delete: "))
            removed_alarm = alarms.pop(index - 1)
            print(f"🗑️ Deleted alarm: {removed_alarm}")
        except:
            print("❌ Invalid selection.")

def monitor_alarms():
    print("🔍 Alarm monitoring started...")
    print("Press Ctrl+C to stop monitoring.")

    try:
        while True:
            current_time = datetime.now().strftime("%H:%M")

            for alarm in alarms[:]:
                if current_time == alarm:

                    print("\a")  # Terminal beep

                    print("\n" + "=" * 50)
                    print("🚨 ALARM ALERT 🚨")
                    print("🔔 WAKE UP! WAKE UP! 🔔")
                    print(f"⏰ Current Time: {current_time}")
                    print("=" * 50)

                    alarms.remove(alarm)

            time.sleep(30)

    except KeyboardInterrupt:
        print("\n⛔ Monitoring stopped.")

while True:
    print("\n" + "=" * 40)
    print("        ⏰ ALARM CLOCK CLI")
    print("=" * 40)
    print("1. Set Alarm")
    print("2. View Alarms")
    print("3. Delete Alarm")
    print("4. Start Monitoring")
    print("5. Exit")
    print("=" * 40)

    choice = input("Choose an option: ")

    if choice == "1":
        set_alarm()

    elif choice == "2":
        view_alarms()

    elif choice == "3":
        delete_alarm()

    elif choice == "4":
        monitor_alarms()

    elif choice == "5":
        print("👋 Goodbye!")
        break

    else:
        print("❌ Invalid choice. Please try again.")