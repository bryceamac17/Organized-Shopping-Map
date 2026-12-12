# Organized-Shopping-Map
CIS 116 Group 17 Python Project

## Team Members
- Bryson McConeghey
- Samuel Bonham
- Justin Entgelmeier

## Project Description
We created our program to help grocery shoppers, especially those shoppung for delivery orders. The goal was to make shopping more efficient by organizing items by location and creating a recommended route through the store. The program also allows the user to calculate shopping costs and save their cart for the future.

## How to Run
Open the project folder in VS Code, open main.py, and click the Run button in the top right corner.
Also, you could run the program from the terminal using "py main.py"

## Python Version
Python 3.14.7

## Known Limitations
- Each aisle is limited to four sections.
- Items cannot be edited or removed through the menu.
- The shopping route may not always be the shortest possible route.

## Features
1. Enter Item - Allows the user to add an item with is aisle, section, price, and quantity
2. Find Item Location - Searches the cart for the location of a specific item
3. Summarize Cart - Calculates the total cost including taxes and fees
4. Print Shopping Layout - Displays the recommended shopping route.
5. Image Shopping Layout - Displays a visual image of the aisles and where the items are locatated at.
6. Exit - Saves the cart and closes the program.

## Sorting
This program uses the bubble sort format that we learned in class to organize items by aisle and section. It the determines which direction to travel through each aisle to reduce the unneccasry walking.

## Saving Data
The shopping cart data is saved in cart.json, it starts with a sample of 15 different items in the cart. It saves the cart data to the json file when the prgram is exited. It then loads it again when the program is reopened. If the file is missing or contains invalid JSON, the porgram just starts with an empty cart.

## Project Files
- main.py - Main menu
- cart.py - Item entry, searching, and cost calculations
- sorting.py - Sorting and shopping route
- layout.py - Visual shopping map
- shopping_cart.py - Saving and loading cart data

## Changes to Project Scope

We implemented all six planned menu options. We used a snake pattern shopping route and a horizontal ASCII map. The optional extensions were not implemented.