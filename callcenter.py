# Real-Time Event Processing System using Queue

queue = []

def add_event(event):
    queue.append(event)
    print("Event added successfully.")

def process_event():
    if not queue:
        print("No events to process.")
    else:
        print("Processing event:", queue.pop(0))

def display_events():
    if not queue:
        print("No pending events.")
    else:
        print("Pending events:")
        for e in queue:
            print("-", e)

def cancel_event(event):
    if event in queue:
        queue.remove(event)
        print("Event canceled successfully.")
    else:
        print("Event not found or already processed.")

while True:
    print("\n--- Real-Time Event Processing Menu ---")
    print("1. Add an Event")
    print("2. Process Next Event")
    print("3. Display Pending Events")
    print("4. Cancel an Event")
    print("5. Exit")

    ch = int(input("Enter your choice: "))

    if ch == 1:
        e = input("Enter event name: ")
        add_event(e)
    elif ch == 2:
        process_event()
    elif ch == 3:
        display_events()
    elif ch == 4:
        e = input("Enter event name to cancel: ")
        cancel_event(e)
    elif ch == 5:
        print("Exiting...")
        break
    else:
        print("Invalid choice! Try again.")
