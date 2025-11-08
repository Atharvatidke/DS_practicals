# Employee Salary Sorting System

def selection_sort(arr):
    n = len(arr)
    for i in range(n - 1):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr

def bubble_sort(arr):
    n = len(arr)
    for i in range(n - 1):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

def display_top_five(arr):
    if len(arr) < 5:
        top = arr[::-1]
    else:
        top = arr[-5:][::-1]
    print("Top 5 highest salaries:")
    for s in top:
        print(s)

salaries = []

while True:
    print("\n--- Employee Salary Sorting Menu ---")
    print("1. Enter Employee Salaries")
    print("2. Sort using Selection Sort")
    print("3. Sort using Bubble Sort")
    print("4. Display Top 5 Highest Salaries")
    print("5. Exit")

    ch = int(input("Enter choice: "))

    if ch == 1:
        n = int(input("Enter number of employees: "))
        salaries = [float(input(f"Enter salary {i+1}: ")) for i in range(n)]
    elif ch == 2:
        if not salaries:
            print("No salaries entered!")
        else:
            selection_sort(salaries)
            print("Salaries sorted (Selection Sort):", salaries)
    elif ch == 3:
        if not salaries:
            print("No salaries entered!")
        else:
            bubble_sort(salaries)
            print("Salaries sorted (Bubble Sort):", salaries)
    elif ch == 4:
        if not salaries:
            print("No salaries entered!")
        else:
            display_top_five(salaries)
    elif ch == 5:
        print("Exiting...")
        break
    else:
        print("Invalid choice! Try again.")
