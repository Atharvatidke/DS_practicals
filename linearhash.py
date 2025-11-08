# Hash Table using Division Method and Linear Probing

SIZE = 10
hash_table = [None] * SIZE

def hash_func(key):
    return key % SIZE

def insert(key):
    index = hash_func(key)
    start = index
    while hash_table[index] is not None and hash_table[index] != "DELETED":
        index = (index + 1) % SIZE
        if index == start:
            print("Hash table is full! Cannot insert.")
            return
    hash_table[index] = key
    print("Key inserted successfully!")

def search(key):
    index = hash_func(key)
    start = index
    while hash_table[index] is not None:
        if hash_table[index] == key:
            print(f"Key {key} found at index {index}")
            return
        index = (index + 1) % SIZE
        if index == start:
            break
    print("Key not found.")

def delete(key):
    index = hash_func(key)
    start = index
    while hash_table[index] is not None:
        if hash_table[index] == key:
            hash_table[index] = "DELETED"
            print("Key deleted successfully!")
            return
        index = (index + 1) % SIZE
        if index == start:
            break
    print("Key not found.")

def display():
    print("\n--- Hash Table State ---")
    for i in range(SIZE):
        print(f"Index {i}: {hash_table[i]}")

# ---------------- Menu ----------------
while True:
    print("\n--- Hash Table (Linear Probing) Menu ---")
    print("1. Insert Key")
    print("2. Search Key")
    print("3. Delete Key")
    print("4. Display Hash Table")
    print("5. Exit")

    ch = int(input("Enter your choice: "))

    if ch == 1:
        k = int(input("Enter key (integer): "))
        insert(k)
    elif ch == 2:
        k = int(input("Enter key to search: "))
        search(k)
    elif ch == 3:
        k = int(input("Enter key to delete: "))
        delete(k)
    elif ch == 4:
        display()
    elif ch == 5:
        print("Exiting...")
        break
    else:
        print("Invalid choice! Try again.")

