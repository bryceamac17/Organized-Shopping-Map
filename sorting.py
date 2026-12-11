#This is a temporary shopping cart dictionary I am using to start coding
# cart = {
#     "Bread": {"aisle": 3, "section": 2, "price": 2.99, "quantity": 1},
#     "Milk": {"aisle": 1, "section": 4, "price": 3.49, "quantity": 2},
#     "Rice": {"aisle": 3, "section": 1, "price": 4.99, "quantity": 1}
# }

# cart = {
#     "Bread": {"aisle": 3, "section": 2, "price": 2.99, "quantity": 1},
#     "Milk": {"aisle": 1, "section": 4, "price": 3.49, "quantity": 2},
#     "Rice": {"aisle": 3, "section": 1, "price": 4.99, "quantity": 1},
#     "Apples": {"aisle": 1, "section": 1, "price": 1.99, "quantity": 3},
#     "Chips": {"aisle": 5, "section": 3, "price": 4.49, "quantity": 1},
#     "Pasta": {"aisle": 5, "section": 1, "price": 2.49, "quantity": 2},
#     "Chicken": {"aisle": 6, "section": 4, "price": 8.99, "quantity": 1}
# }

#This function sorts all the items in the cart dictionary using bubble sort
def sort_items(cart):
    items = []

    # This adds all off the items in the cart dicitionary into a list called items
    for item in cart:
        items.append(item)

    #This bubble sorts the aisles in order and if they tie then it looks at section, also it sorts from low to high
    is_sorted = False
    while not is_sorted:

        is_sorted = True

        for i in range(len(items)- 1 ):
            # Swaps the items if they are in the wrong aisle order
            # or if they are in the same aisle but the wrong section order
            if ((cart[items[i]]["aisle"]) > (cart[items[i+1]]["aisle"])) or (((cart[items[i]]["aisle"]) == (cart[items[i+1]]["aisle"])) and ((cart[items[i]]["section"]) > (cart[items[i+1]]["section"]))):
                temp = items[i]
                items[i] = items[i+1]
                items[i+1] = temp
                is_sorted = False
    return items

# This function creates a list of the aisles that actually have items in them
def find_occupied_aisles(cart, items):
    # Create a list of aisles containing items, without duplicates
    occupied_aisles = []

    # This look fills occpied_ailses with a list of the aisles that actually are needed to walk through
    for item in items:
        if cart[item]["aisle"] not in occupied_aisles:
            occupied_aisles.append(int(cart[item]["aisle"]))

    return occupied_aisles

#This function lets us do a snake pattern but skip aisles that dont have any items needed in them.
def generate_route(cart):
    items = sort_items(cart)
    occupied_aisles = find_occupied_aisles(cart, items)
    # Track which end of the aisles the shopper is on
    current_section = 1


    # Store items in their final shopping order
    route = []

    #This creates a list for easch aisle, each list contains the items that are withing that aisle
    for aisle in occupied_aisles:
        aisle_items = []

        for item in items:
            if cart[item]["aisle"] == aisle:
                aisle_items.append(item)

        first_section = cart[aisle_items[0]]["section"]
        last_section = cart[aisle_items[-1]]["section"]

        if current_section <= 2:
            for item in aisle_items:
                route.append(item)
            current_section = last_section
        else:
            for i in range(len(aisle_items)-1, -1, -1):
                route.append(aisle_items[i])
            current_section = first_section
    return route



def print_shopping_route(cart):
    route = generate_route(cart)

    if len(route) == 0:
        print("Your shopping cart is empty.")
        return

    print("\nRecommended Shopping Route:")

    for i in range(len(route)):
        item = route[i]
        aisle = cart[item]["aisle"]
        section = cart[item]["section"]

        print(f"{i+1}. {item} - Aisle {aisle}, Section {section}")


# print_shopping_route(cart)