# Library Borrow Record Management System

def avg_borrowed(members):
    return sum(members) / len(members) if members else 0

def highest_lowest(books):
    high = max(books)
    low = min(books)
    return high, low

def count_zero(members):
    return sum(1 for x in members if x == 0)

def mode(books):
    freq = {}
    for b in books:
        freq[b] = freq.get(b, 0) + 1
    return max(freq, key=freq.get)

books = []
members = []

while True:
    print("\n--- Library Borrow Record Menu ---")
    print("1. Enter borrow data")
    print("2. Compute average books borrowed by members")
    print("3. Find highest and lowest borrowed book")
    print("4. Count members with 0 borrowings")
    print("5. Find most frequent borrow count (mode)")
    print("6. Exit")

    ch = int(input("Enter choice: "))

    if ch == 1:
        n = int(input("Enter number of books: "))
        books = [int(input(f"Borrow count for book {i+1}: ")) for i in range(n)]
        m = int(input("Enter number of members: "))
        members = [int(input(f"Books borrowed by member {i+1}: ")) for i in range(m)]
    elif ch == 2:
        print("Average borrowed:", avg_borrowed(members))
    elif ch == 3:
        if books:
            high, low = highest_lowest(books)
            print("Highest borrow count:", high)
            print("Lowest borrow count:", low)
        else:
            print("No book data available.")
    elif ch == 4:
        print("Members with 0 borrowings:", count_zero(members))
    elif ch == 5:
        if books:
            print("Most frequent borrow count (mode):", mode(books))
        else:
            print("No book data available.")
    elif ch == 6:
        print("Exiting...")
        break
    else:
        print("Invalid choice! Try again.")
