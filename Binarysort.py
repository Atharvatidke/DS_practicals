# E-commerce Customer Account Search System

def linear_search(arr, x):
    for i in range(len(arr)):
        if arr[i] == x:
            return i
    return -1

def binary_search(arr, x):
    low, high = 0, len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == x:
            return mid
        elif arr[mid] < x:
            low = mid + 1
        else:
            high = mid - 1
    return -1

ids = []

while True:
    print("\n--- E-Commerce Account Search Menu ---")
    print("1. Enter Customer Account IDs")
    print("2. Linear Search")
    print("3. Binary Search (List must be sorted)")
    print("4. Exit")

    ch = int(input("Enter choice: "))

    if ch == 1:
        n = int(input("Enter number of customer IDs: "))
        ids = [int(input(f"Enter ID {i+1}: ")) for i in range(n)]
    elif ch == 2:
        if not ids:
            print("No data! Enter IDs first.")
        else:
            x = int(input("Enter ID to search: "))
            pos = linear_search(ids, x)
            print("ID found at position" if pos != -1 else "ID not found.", pos + 1 if pos != -1 else "")
    elif ch == 3:
        if not ids:
            print("No data! Enter IDs first.")
        else:
            ids.sort()
            x = int(input("Enter ID to search: "))
            pos = binary_search(ids, x)
            print("ID found at position" if pos != -1 else "ID not found.", pos + 1 if pos != -1 else "")
    elif ch == 4:
        print("Exiting...")
        break
    else:
        print("Invalid choice! Try again.")
