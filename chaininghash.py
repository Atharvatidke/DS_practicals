# Hash Table Implementation using Chaining

SIZE = 10
hash_table = [[] for _ in range(SIZE)]

def hash_func(key):
    return key % SIZE

def insert(key, value):
    index = hash_func(key)
    for pair in hash_table[index]:
        if pair[0] == key:
            pair[1] = value
            print("Value updated successfully!")
            return
    hash_table[index].append([key, value])
    print("Key-Value pair inserted!")

def search(key):
    index = hash_func(key)
    for pair in hash_table[index]:
        if pair[0] == key:
            print(f"Key {key} found with Value: {pair[1]}")
            return
    print("Key not found.")

def delete(key):
    index = hash_func(key)
    for pair in hash_table[index]:
        if pair[0] == key:
            hash_table[index].remove(pair)
            print("Key deleted successfully!")
            return
    print("Key not found.")

def display():
    print("\n--- Hash Table State ---")
    for i in range(SIZE):
        print(f"Index {i}: {hash_table[i]}")

# ---------------- Menu Section ----------------
while True:
    print("\n--- Hash Table Menu ---")
    print("1. Insert Key-Value Pair")
    print("2. Search for a Key")
    print("3. Delete a Key")
    print("4. Display Hash Table")
    print("5. Exit")

    ch = int(input("Enter your choice: "))

    if ch == 1:
        k = int(input("Enter Key (integer): "))
        v = input("Enter Value: ")
        insert(k, v)
    elif ch == 2:
        k = int(input("Enter Key to search: "))
        search(k)
    elif ch == 3:
        k = int(input("Enter Key to delete: "))
        delete(k)
    elif ch == 4:
        display()
    elif ch == 5:
        print("Exiting...")
        break
    else:
        print("Invalid choice! Try again.")
