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

