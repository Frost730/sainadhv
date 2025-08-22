items = []

def print_items():
    for i, (item, weight, rate) in enumerate(items, start=1):
        print(f"{i}. {item} - Weight: {weight}kg, Rate: ${rate} per kg")

def total():
    print("\nCurrent items:")
    total_cost = 0
    for i, (item, weight, rate) in enumerate(items, start=1):
        print(f"{i}. {item} - Weight: {weight}kg, Rate: ${rate} per kg")
        total_cost += weight * rate
    print(f"\nTotal cost of all items: ${total_cost:.2f}")

while True:
    print("\n1) Add  2) View  3) Delete  4) Update  5) Total  6) Exit")
    choice = input("Enter choice: ").strip()
    
    if choice == "1":
        item_name = input("Enter the item name: ").strip()
        weight = float(input("Enter the weight (kg): "))
        rate = float(input("Enter the rate ($ per kg): "))
        items.append((item_name, weight, rate))
        print(f"{item_name} added with weight {weight}kg and rate ${rate} per kg.")
    
    elif choice == "2":
        if not items:
            print("No items found.")
        else:   
            print_items()
    
    elif choice == "3":
        item_name = input("Enter the item name to delete: ").strip()
        for idx, (name, _, _) in enumerate(items):
            if name.lower() == item_name.lower():
                del items[idx]
                print(f"{item_name} deleted.")
                break
        else:
            print(f"{item_name} not found.")
    
    elif choice == "4":
        item_name = input("Enter the item name to update: ").strip()
        for idx, (name, _, _) in enumerate(items):
            if name.lower() == item_name.lower():
                weight = float(input("Enter the new weight (kg): "))
                rate = float(input("Enter the new rate ($ per kg): "))
                items[idx] = (item_name, weight, rate)
                print(f"{item_name} updated to weight {weight}kg and rate ${rate} per kg.")
                break
        else:
            print(f"{item_name} not found.")
    
    elif choice == "5":
        if not items:
            print("No items to total.")
        else:
            total()

    elif choice == "6":
        print("Exiting...")
        break

    else:
        print("Invalid choice, please try again.")
