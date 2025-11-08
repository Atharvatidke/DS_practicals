# Student Record Management using Singly Linked List

class Node:
    def __init__(self, roll, name, marks):
        self.roll = roll
        self.name = name
        self.marks = marks
        self.next = None

class StudentList:
    def __init__(self):
        self.head = None

    def add(self, roll, name, marks):
        new_node = Node(roll, name, marks)
        if not self.head:
            self.head = new_node
        else:
            temp = self.head
            while temp.next:
                temp = temp.next
            temp.next = new_node
        print("Record added successfully!")

    def delete(self, roll):
        temp = self.head
        prev = None
        while temp and temp.roll != roll:
            prev = temp
            temp = temp.next
        if not temp:
            print("Record not found.")
            return
        if not prev:
            self.head = temp.next
        else:
            prev.next = temp.next
        print("Record deleted successfully!")

    def update(self, roll, name, marks):
        temp = self.head
        while temp:
            if temp.roll == roll:
                temp.name = name
                temp.marks = marks
                print("Record updated successfully!")
                return
            temp = temp.next
        print("Record not found.")

    def search(self, roll):
        temp = self.head
        while temp:
            if temp.roll == roll:
                print(f"Found -> Roll: {temp.roll}, Name: {temp.name}, Marks: {temp.marks}")
                return
            temp = temp.next
        print("Record not found.")

    def sort(self, key):
        if not self.head or not self.head.next:
            return
        swapped = True
        while swapped:
            swapped = False
            temp = self.head
            while temp.next:
                if (key == 'roll' and temp.roll > temp.next.roll) or \
                   (key == 'marks' and temp.marks > temp.next.marks):
                    temp.roll, temp.next.roll = temp.next.roll, temp.roll
                    temp.name, temp.next.name = temp.next.name, temp.name
                    temp.marks, temp.next.marks = temp.next.marks, temp.marks
                    swapped = True
                temp = temp.next
        print("Records sorted successfully!")

    def display(self):
        if not self.head:
            print("No records to display.")
            return
        temp = self.head
        print("\n--- Student Records ---")
        while temp:
            print(f"Roll: {temp.roll}, Name: {temp.name}, Marks: {temp.marks}")
            temp = temp.next

# ----------- Menu Section -----------
students = StudentList()

while True:
    print("\n--- Student Record Management Menu ---")
    print("1. Add Record")
    print("2. Delete Record")
    print("3. Update Record")
    print("4. Search Record")
    print("5. Sort by Roll No")
    print("6. Sort by Marks")
    print("7. Display All Records")
    print("8. Exit")

    ch = int(input("Enter your choice: "))

    if ch == 1:
        r = int(input("Enter Roll No: "))
        n = input("Enter Name: ")
        m = float(input("Enter Marks: "))
        students.add(r, n, m)
    elif ch == 2:
        r = int(input("Enter Roll No to delete: "))
        students.delete(r)
    elif ch == 3:
        r = int(input("Enter Roll No to update: "))
        n = input("Enter new Name: ")
        m = float(input("Enter new Marks: "))
        students.update(r, n, m)
    elif ch == 4:
        r = int(input("Enter Roll No to search: "))
        students.search(r)
    elif ch == 5:
        students.sort('roll')
    elif ch == 6:
        students.sort('marks')
    elif ch == 7:
        students.display()
    elif ch == 8:
        print("Exiting...")
        break
    else:
        print("Invalid choice! Try again.")
