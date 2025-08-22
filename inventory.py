items = {
    
}

def print_items():
    #print("\nCurrent items:")
    for i, (item, (weight, rate)) in enumerate(items.items(), start=1):
        print(f"{i}. {item} - Weight: {weight}kg, Rate: ${rate} per kg")

def total():
    print("\nCurrent items:")
    total = 0
    for i, (item, (weight, rate)) in enumerate(items.items(), start=1):
        print(f"{i}. {item} - Weight: {weight}kg, Rate: ${rate} per kg")
        total = total + rate

print_items()

while True:
    print("\n1) Add  2) View  3) Delete  4) Update  5) Exit")
    choice = input("Enter choice: ")
    
    if choice == "1":
        item_name = input("Enter the item name: ").strip()
        weight = float(input("Enter the weight (kg): "))
        rate = float(input("Enter the rate ($ per kg): "))
        items[item_name] = (weight, rate)
        print(f"{item_name} added with weight {weight}kg and rate ${rate} per kg.")
    
    elif choice == "2":
        print_items()
    
    elif choice == "3":
        item_name = input("Enter the item name to delete: ").strip()
        if item_name in items:
            del items[item_name]
            print(f"{item_name} deleted.")
        else:
            print(f"{item_name} not found.")
    
    elif choice == "4":
        item_name = input("Enter the item name to update: ").strip()
        if item_name in items:
            weight = float(input("Enter the new weight (kg): "))
            rate = float(input("Enter the new rate ($ per kg): "))
            items[item_name] = (weight, rate)
            print(f"{item_name} updated to weight {weight}kg and rate ${rate} per kg.")
        else:
            print(f"{item_name} not found.")
    
    elif choice == "5":
        print("Exiting....")
        break
    else:
        print("Invalid choice, please try again.")