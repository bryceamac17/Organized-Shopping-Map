def main():
    """Test the assigned functions using the example cart from the PDF."""
    cart = {} #Should this be its own json file we manage? 

    # Keep the PDF's option numbers; layout options 4 and 5 are outside this scope.
    while True:
        print("\n1. Enter Item")
        print("2. Find Item Location")
        print("3. Summarize Cart")
      #Other options here!!!!
        print("6. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            enter_item(cart)
        elif choice == "2":
            find_item_location(cart)
        elif choice == "3":
            checkout_summary(cart)
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Choose 1, 2, 3, or 6.")


main()
