import json

def save_cart(cart):
    with open("cart.json", "w") as file:
        json.dump(cart, file)

def load_cart():
    try:
        with open("cart.json", "r") as file:
            cart = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError): #Found json.JSONDecoderError online to help handle invalid json files.
        cart = {}

    return cart


def print_shopping_layout(cart):
    if len(cart) == 0:
        print("Cart is empty.")
        return

    items = sort_items(cart)
    occupied_aisles = find_occupied_aisles(cart, items)
    max_aisle = occupied_aisles[-1]

    print("\n          SHOPPING MAP")
    print("Aisle     4     3     2     1")
    print("------------------------------")

    for aisle in range(1, max_aisle + 1):
        print(f"{aisle:3}     ", end="")

        for section in range(4, 0, -1):
            found_item = False

            for item in items:
                if cart[item]["aisle"] == aisle and cart[item]["section"] == section:
                    found_item = True

            if found_item:
                print("[ X ] ", end="")
            else:
                print("[   ] ", end="")

        print()

    print("\nX = Item to collect")