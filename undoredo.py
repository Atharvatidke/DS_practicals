# Real-Time Undo/Redo Text Editor using Stack

undo_stack = []
redo_stack = []
document = ""

def make_change(text):
    global document
    undo_stack.append(document)   # Save current state before change
    document += text
    redo_stack.clear()            # Clear redo history after new change

def undo():
    global document
    if not undo_stack:
        print("Nothing to undo.")
    else:
        redo_stack.append(document)
        document = undo_stack.pop()

def redo():
    global document
    if not redo_stack:
        print("Nothing to redo.")
    else:
        undo_stack.append(document)
        document = redo_stack.pop()

def display():
    print("Current Document State:\n", document if document else "[Empty Document]")

while True:
    print("\n--- Text Editor (Undo/Redo System) ---")
    print("1. Make a Change")
    print("2. Undo Last Action")
    print("3. Redo Last Action")
    print("4. Display Document State")
    print("5. Exit")

    ch = int(input("Enter choice: "))

    if ch == 1:
        text = input("Enter text to add: ")
        make_change(text)
    elif ch == 2:
        undo()
    elif ch == 3:
        redo()
    elif ch == 4:
        display()
    elif ch == 5:
        print("Exiting...")
        break
    else:
        print("Invalid choice! Try again.")
