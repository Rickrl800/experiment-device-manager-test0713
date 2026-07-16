# Experiment Device Manager - single-file classroom starter
# This program is intentionally kept in one file for the Week 1 demonstration.
# It works, but the structure will become difficult to maintain as features grow.

print("=" * 72)
print("EXPERIMENT DEVICE AND TASK MANAGER - v0.1")
print("=" * 72)

# All data is kept in memory. Closing the program removes new records.

devices = [
    {
        "id": "OSC-01",
        "name": "Digital Oscilloscope",
        "category": "Measurement",
        "location": "Electronics Lab A",
        "status": "available",
        "tasks": ["Check probe compensation"]
    },
    {
        "id": "PSU-02",
        "name": "DC Power Supply",
        "category": "Power",
        "location": "Electronics Lab A",
        "status": "in_use",
        "tasks": ["Return to cabinet after experiment"]
    },
    {
        "id": "DMM-03",
        "name": "Digital Multimeter",
        "category": "Measurement",
        "location": "Project Room",
        "status": "maintenance",
        "tasks": ["Replace fuse", "Run calibration test"]
    }
]

number_of_devices = len(devices)
last_action = "Program started"

LINE_WIDTH = 72
def display_device(device, title=None):
    if title is not None:
        print("\n" + title)
        print("=" * LINE_WIDTH)

    print("ID: " + device["id"])
    print("Name: " + device["name"])
    print("Category: " + device["category"])
    print("Location: " + device["location"])
    print("Status: " + device["status"])

    if len(device["tasks"]) == 0:
        print("Tasks: None")
    else:
        print("Tasks: " + "; ".join(device["tasks"]))

while True:
    print("\n" + "-" * 72)
    print("1. Add a device")
    print("2. List all devices")
    print("3. Search by device ID")
    print("4. Update device status")
    print("5. Add a maintenance task")
    print("6. Show task summary")
    print("0. Exit")
    print("-" * 72)

    choice = input("Choose an option: ").strip()

    if choice == "1":
        device_id = input("Device ID: ").strip().upper()
        duplicate = False
        for device in devices:
            if device["id"] == device_id:
                duplicate = True
        if duplicate:
            print("Error: This device ID already exists.")
        elif device_id == "":
            print("Error: Device ID cannot be empty.")
        else:
            device_name = input("Device name: ").strip()
            category = input("Category: ").strip()
            location = input("Location: ").strip()
            status = input("Status (available/in_use/maintenance): ").strip().lower()
            if status not in ["available", "in_use", "maintenance"]:
                status = "available"
                print("Unknown status. The program used 'available' instead.")
            new_device = {
                "id": device_id,
                "name": device_name,
                "category": category,
                "location": location,
                "status": status,
                "tasks": []
            }
            devices.append(new_device)
            number_of_devices = len(devices)
            last_action = "Added " + device_id
            print("Device added successfully.")

    elif choice == "2":
            for device in devices:
                display_device(device)
                print("-"*LINE_WIDTH)

        # if len(devices) == 0:
        #     print("No devices found.")
        # else:
        #     print("\nALL DEVICES")
        #     print("=" * 72)
        #     for device in devices:
        #         print("ID: " + device["id"])
        #         print("Name: " + device["name"])
        #         print("Category: " + device["category"])
        #         print("Location: " + device["location"])
        #         print("Status: " + device["status"])
        #         if len(device["tasks"]) == 0:
        #             print("Tasks: None")
        #         else:
        #             print("Tasks: " + "; ".join(device["tasks"]))
        #         print("-" * 72)
        #     print("Total devices: " + str(len(devices)))
            last_action = "Listed all devices"

    elif choice == "3":
        target_id = input("Enter a device ID: ").strip().upper()
        found = False
        for device in devices:
            if device["id"] == target_id:
                found = True
                print("\nDEVICE FOUND")
                display_device(device)
                print("-"*LINE_WIDTH)
                # print("=" * 72)
                # print("ID: " + device["id"])
                # print("Name: " + device["name"])
                # print("Category: " + device["category"])
                # print("Location: " + device["location"])
                # print("Status: " + device["status"])
                # if len(device["tasks"]) == 0:
                #     print("Tasks: None")
                # else:
                #     print("Tasks: " + "; ".join(device["tasks"]))
        if found == False:
            print("No device matched that ID.")
        last_action = "Searched for " + target_id

    elif choice == "4":
        target_id = input("Device ID to update: ").strip().upper()
        found = False
        for device in devices:
            if device["id"] == target_id:
                found = True
                print("Current status: " + device["status"])
                new_status = input("New status (available/in_use/maintenance): ").strip().lower()
                if new_status == "available" or new_status == "in_use" or new_status == "maintenance":
                    device["status"] = new_status
                    print("Status updated.")
                    last_action = "Updated status for " + target_id
                else:
                    print("Status was not changed because the value is invalid.")
        if not found:
            print("No device matched that ID.")

    elif choice == "5":
        target_id = input("Device ID: ").strip().upper()
        found = False
        for device in devices:
            if device["id"] == target_id:
                found = True
                task_text = input("Task description: ").strip()
                if task_text == "":
                    print("Task cannot be empty.")
                else:
                    device["tasks"].append(task_text)
                    print("Task added.")
                    last_action = "Added a task to " + target_id
        if found == False:
            print("No device matched that ID.")

    elif choice == "6":
        print("\nTASK SUMMARY")
        print("=" * 72)
        task_count = 0
        for device in devices:
            if len(device["tasks"]) > 0:
                print(device["id"] + " - " + device["name"])
                for task in device["tasks"]:
                    task_count = task_count + 1
                    print("  [ ] " + task)
        if task_count == 0:
            print("No pending tasks.")
        else:
            print("-" * 72)
            print("Total pending tasks: " + str(task_count))
        print("Last action: " + last_action)

    elif choice == "0":
        print("Program closed. New records were not saved to a file.")
        break

    else:
        print("Invalid menu option. Please choose 0-6.")
