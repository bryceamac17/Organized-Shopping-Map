# Draw an empty aisle
def draw_empty_aisle(aisle_num):
    print(f"\nAISLE {aisle_num}")

    print("+-------+")
    print("|   4   |")
    print("+-------+")
    print("|   3   |")
    print("+-------+")
    print("|   2   |")
    print("+-------+")
    print("|   1   |")
    print("+-------+")

# Draw an aisle with an item highlighted
# section must be 1-4
def draw_item_aisle(aisle_num, section_num, item_name):
    print(f"\nAISLE {aisle_num}")

    for section in range(4, 0, -1):

        if section == section_num:
            print("+-------+")
            print("|   X   |")
            print("+-------+")
        else:
            print("+-------+")
            print(f"|   {section}   |")
            print("+-------+")

    print(f"Item: {item_name}")

# Print visual shopping layout
def print_shopping_layout(items):

    if len(items) == 0:
        print("Cart is empty.")
        return

    # Find highest aisle number
    max_aisle = 0

    for item in items:
        aisle = items[item]["aisle"]

        if aisle > max_aisle:
            max_aisle = aisle

    # Draw each aisle
    for aisle_num in range(1, max_aisle + 1):

        found_item = False

        for item_name in items:

            if items[item_name]["aisle"] == aisle_num:

                section = items[item_name]["section"]

                draw_item_aisle(
                    aisle_num,
                    section,
                    item_name
                )

                found_item = True

        if not found_item:
            draw_empty_aisle(aisle_num)
