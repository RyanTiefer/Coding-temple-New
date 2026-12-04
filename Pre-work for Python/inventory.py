# Inventory list

inventory = {
    "laptop": {"price": 999.99, "quantity": 20},
    "mouse": {"price": 29.99, "quantity": 50},
    "wifi adapter": {"price": 39.99, "quantity": 30},
    "laptop fan": {"price": 24.99, "quantity": 40},
}

print("\n" + "=" * 40)
print("         Inventory")
print("=" * 40)


# creating formatted inventory list
def display_inventory():
    """Printed inventory in formatted table"""
    for (
        name,
        detail,
    ) in (
        inventory.items()
    ):  # use's mulitiple variables in inventory.items to return a set list from the dictonary
        print(f"\n{name} | ${detail['price']:.2f} | {detail['quantity']}")


display_inventory()

# Creating total value prompt

total_value = (
    0  # starting the running count at zero so that we can add it the to price later on
)
for name, detail in inventory.items():
    total_value = (
        total_value + detail["price"] * detail["quantity"]
    )  # creating a total_value variable to our total value running count of zero so the program knows to add each item to the empty bin.
print(f"\nTotal value: ${total_value:.2f}")

# User item lookup

print("\n--- Product Lookup ---")
search = input(
    f"What item are you looking for?\n"
)  # created search variable as the input and put it into my item variable to return what user had input
item = inventory.get(search)
if not item:
    print(
        f"\nSorry {search} is not in inventory."
    )  # prints out invalid user input cant quite figure how to get the return to work on this!
else:
    # Displays product if user input was an item in inventory with price and quantity added on.
    print(f"\nProduct: {search}")
    print(f"\nPrice: ${item['price']:.2f}")
    print(f"\nQuantity: {item['quantity']}")

# User updated quantity of product

print(f"\n--- Update Quantity ---")
product = input("What product would you like to change?\n")

if product in inventory:
    change = int(input("Enter change: "))
    inventory[product]["quantity"] = inventory[product]["quantity"] + change
    print(f"\nUpdated count for {product} is {inventory[product]['quantity']}")
else:
    print(f"\nSorry {product} isnt in inventory.")

# using a set to track low stock product

low_stock = set()
for name, detail in inventory.items():
    if detail["quantity"] < 10:
        low_stock.add(name)


if len(low_stock) > 0:
    print("\n === LOW STOCK ALERT! ===")
    print("These products need restocking: ")
    for name in low_stock:
        print(f" {name}: {inventory[name]['quantity']} are left!")
else:
    print("\nAll products are well stocked.")
