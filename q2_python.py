# Question 2 - Arrays and Loops
# Topic: Inventory Tracker
#
# Task 1:
# Declare an empty list called inventory to store item names as strings.

# Add your code here
# create an array for inventory
inventory = []

# Task 2:
# Write a function called addItem(itemName) that adds the given item to the
# inventory list. If the item already exists, print a message instead of adding it.
# Example message: "Mouse is already in inventory."

def addItem(itemName):
    # Add your code here
    # check if item is in the inventory, if the item is found, print the necessary item
    if itemName in inventory:
        print(f"{itemName} is already in inventory.")
    # if item is not in the inventory, add item to the inventory
    else:
        inventory.append(itemName)

# Task 3:
# Write a function called listInventory() that prints all items in the inventory.
# If the inventory is empty, print: "Inventory is empty."

def listInventory():
    # Add your code here
    # check if there is at least an item in the inventory, print the list if there is
    if inventory:
        print("Inventory:", inventory)
    # if there is no item in the inventory
    else:
        print("Inventory is empty.")


# Task 4:
# Call the functions in this order and observe the output:
addItem("Laptop")
addItem("Mouse")
addItem("Keyboard")
addItem("Mouse")   # Should trigger duplicate warning
listInventory()

# Expected output:
# Mouse is already in inventory.
# Inventory: ['Laptop', 'Mouse', 'Keyboard']