def get_positive_integer(prompt):
    """Keep asking until the user enters a whole number greater than zero."""
    while True:
        text = input(prompt)
        if text.isdecimal():
            number = int(text)
            if number > 0:
                return number
        print("Enter a whole number greater than 0.")


def get_nonnegative_decimal(prompt):
    while True:
        try:
            number = float(input(prompt))
            if number >= 0:
                return number
        except ValueError:
            pass

        print("Enter a number 0 or greater, without $ or %.")

def enter_item(cart):
    """Ask for a new item and store its details in the nested dictionary."""
    while True:
        item_name = input("New item name: ").strip()
        duplicate = False
        for existing_name in cart:
            if existing_name.lower() == item_name.lower():
                duplicate = True

        if item_name != "" and not duplicate:
            break
        print("Enter a nonempty item name that is not already in the cart.")

    aisle = get_positive_integer("Aisle number: ")
    section = get_positive_integer("Section number: ")
    while section > 4:
        print("Section must be between 1 and 4.")
        section = get_positive_integer("Section number: ")
    price = get_nonnegative_decimal("Price per unit: $")
    quantity = get_positive_integer("Quantity to purchase: ")

    cart[item_name] = {
        "aisle": aisle,
        "section": section,
        "price": price,
        "quantity": quantity,
    }
    print(f"Added {item_name} to the cart.")


def find_item_location(cart):
    """Display the aisle and section of an item, ignoring capitalization."""
    search_name = input("Item to find: ").strip()
    for item_name in cart:
        if item_name.lower() == search_name.lower():
            item = cart[item_name]
            print(
                f"{item_name} is in aisle {item['aisle']}, "
                f"section {item['section']}."
            )
            return
    print("That item is not in the cart.")


def cart_summary(cart):
    """List the items and return their total before taxes and fees."""
    subtotal = 0.0
    print("\nCart items:")
    if len(cart) == 0:
        print("The cart is empty.")

    for item_name in cart:
        item = cart[item_name]
        line_total = item["price"] * item["quantity"]
        subtotal += line_total
        print(
            f"{item_name}: {item['quantity']} x ${item['price']:.2f} "
            f"= ${line_total:.2f}"
        )

    print(f"Total before taxes and fees: ${subtotal:.2f}")
    return subtotal


def checkout_summary(cart):
    """List the cart and return its total after an entered tax rate and fee."""
    subtotal = cart_summary(cart)
    tax_rate = get_nonnegative_decimal("Tax rate (enter 8 for 8%): ")
    fee = get_nonnegative_decimal("Flat checkout fee: $")

    # Apply tax to the item subtotal, then add the flat fee without taxing it.
    tax_amount = subtotal * tax_rate / 100
    checkout_total = subtotal + tax_amount + fee

    print(f"Tax ({tax_rate:.2f}%): ${tax_amount:.2f}")
    print(f"Fee: ${fee:.2f}")
    print(f"Total after taxes and fees: ${checkout_total:.2f}")
    return checkout_total


