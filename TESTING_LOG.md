# Testing Log

**Course:** CIS 116 | **Group:** 17  
**Tested by:** Justin Entgelmeier, Bryson McConeghey, Samuel Bonham | **Date:** 12/11/2026

## Main Program Tests

| # | What we tested | Expected result | Actual result | Status |
|---|---|---|---|---|
| 1 | Add an item with a name, location, quantity, and price | The item appears in the cart | Item Appeared in cart | complete |
| 2 | Enter the same item again with different capitalization | Its quantity updates without making a second item | used lowercase names, didn't replicate | complete |
| 3 | Enter an empty item name or location | The program rejects the entry | success | complete |
| 4 | Enter a quantity of 0 or a negative number | The program shows an error | success | complete |
| 5 | Enter a negative price or letters instead of a number | The program shows an error | success | complete |
| 6 | Find an item already in the cart | Its location is displayed | Item location displayed | complete |
| 7 | Search for an item that is not in the cart | The program says the item was not found | Didn't crash, said item wasn't found | complete |
| 8 | Summarize a cart with 2 items at $3.00 each | The estimated item total is $6.00 | Total before tax and fee was 6 | complete |
| 9 | Summarize an empty cart | The program says the cart is empty | success | complete |
| 10 | Choose an invalid menu option | An error appears and the menu stays open | While statement works | complete |
| 11 | Start without `cart.json`, then try a file with invalid JSON | The program starts with an empty cart instead of crashing | Success | complete |

## Layout and Other Planned Features

*Our project plan includes these tests. Mark **Not implemented** if the feature is missing from your final code. Options 4 and 5 were not included in the last revised copy of `main.py` we reviewed.*

| # | What we tested | Expected result | Actual result | Status |
|---|---|---|---|---|
| 13 | Sort items by aisle, then section (option 4) | Lower aisle/section numbers come first | Algorithm successfully sorts | complete |
| 14 | Enter section numbers 0, 1, 4, and 5 | Only sections 1–4 are accepted | 5 prompted for another user input | complete |
| 15 | Display ASCII store layout (option 5) | Items appear in the correct aisle and section | Aisles are complete and displayed. Minor smudge on bottom | complete |
| 16 | Check taxes and fees, if added | The checkout total matches calculation | Option 3 successfully works | complete |
