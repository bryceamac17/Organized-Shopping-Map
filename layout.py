# Justin's original layout code

# # Draw an empty aisle
# def draw_empty_aisle(aisle_num):
#     print(f"\nAISLE {aisle_num}")
#
#     print("+-------+")
#     print("|   4   |")
#     print("+-------+")
#     print("|   3   |")
#     print("+-------+")
#     print("|   2   |")
#     print("+-------+")
#     print("|   1   |")
#     print("+-------+")
#
# # Draw an aisle with an item highlighted
# # section must be 1-4
# def draw_item_aisle(aisle_num, section_num, item_name):
#     print(f"\nAISLE {aisle_num}")
#
#     for section in range(4, 0, -1):
#
#         if section == section_num:
#             print("+-------+")
#             print("|   X   |")
#             print("+-------+")
#         else:
#             print("+-------+")
#             print(f"|   {section}   |")
#             print("+-------+")
#
#     print(f"Item: {item_name}")
#
# # Print visual shopping layout
# def print_shopping_layout(items):
#
#     if len(items) == 0:
#         print("Cart is empty.")
#         return
#
#     # Find highest aisle number
#     max_aisle = 0
#
#     for item in items:
#         aisle = items[item]["aisle"]
#
#         if aisle > max_aisle:
#             max_aisle = aisle
#
#     # Draw each aisle
#     for aisle_num in range(1, max_aisle + 1):
#
#         found_item = False
#
#         for item_name in items:
#
#             if items[item_name]["aisle"] == aisle_num:
#
#                 section = items[item_name]["section"]
#
#                 draw_item_aisle(
#                     aisle_num,
#                     section,
#                     item_name
#                 )
#
#                 found_item = True
#
#         if not found_item:
#             draw_empty_aisle(aisle_num)


# Updated layout to show aisles horizontally
# and display multiple items in the same aisle


# draw aisle with nothing in it
def draw_empty_aisle(aisle_num):
    print("        +-------+-------+-------+-------+")
    print(f"AISLE {aisle_num} |       |       |       |       |")
    print("        +-------+-------+-------+-------+")


# draw aisle and mark sections that have items
def draw_item_aisle(aisle_num, section_nums):
    print("        +-------+-------+-------+-------+")
    print(f"AISLE {aisle_num} |", end="")

    for section in range(4, 0, -1):

        if section in section_nums:
            print("   X   |", end="")
        else:
            print("       |", end="")

    print()
    print("        +-------+-------+-------+-------+")


# print the whole shopping map
def print_shopping_layout(items):

    if len(items) == 0:
        print("Cart is empty.")
        return

    # find the last aisle we need
    max_aisle = 0

    for item in items:
        aisle = items[item]["aisle"]

        if aisle > max_aisle:
            max_aisle = aisle

    print("\n             SHOPPING MAP")
    print("            4       3       2       1")

    # go through each aisle
    for aisle_num in range(1, max_aisle + 1):

        found_item = False
        section_nums = []

        # check what sections have items
        for item_name in items:

            if items[item_name]["aisle"] == aisle_num:

                section = items[item_name]["section"]
                section_nums.append(section)

                found_item = True

        if found_item:
            draw_item_aisle(aisle_num, section_nums)
        else:
            draw_empty_aisle(aisle_num)

        print()

    print("X = Item to collect")