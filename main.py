from sorting import print_shopping_route
from layout import print_shopping_layout
from shopping_cart import save_cart, load_cart
from cart import enter_item, find_item_location, checkout_summary

def main():
    """Test the assigned functions using the example cart from the PDF."""
    cart = load_cart() #Should this be its own json file we manage? 

    # Keep the PDF's option numbers; layout options 4 and 5 are outside this scope.
    while True:
        print("\n1. Enter Item")
        print("2. Find Item Location")
        print("3. Summarize Cart")
        print("4. Print Shopping Layout")
        print("5. Image Shopping Layout")
        print("6. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            enter_item(cart)
        elif choice == "2":
            find_item_location(cart)
        elif choice == "3":
            checkout_summary(cart)
        elif choice == "4":
            print_shopping_route(cart)
        elif choice == "5":
            print_shopping_layout(cart)
        elif choice == "6":
            save_cart(cart)
            print("Goodbye!")
            break
        else:
            print("Invalid option. Choose 1, 2, 3, 4, 5, or 6.")


main()
