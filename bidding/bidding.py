
def find_highest_bidding(bidding_dictionary,bid_amount):
    highest_bid = 0
    highest_bidder = ""

    for name, bid_amount in bidding_dictionary.items():
          
        if bid_amount > highest_bid:
            highest_bid = bid_amount
            highest_bidder = name  # Track the name of the highest bidder

    print(f"The highest bidder is {highest_bidder} with a bid of {highest_bid}")

continue_bidding = True 
bids = {} 

while continue_bidding:
    name = input("What is your name?: ")
    amount = int(input("What's the bid?: "))
    bids[name] = amount  

    restart = input("Are there more bidders? Type 'yes' or 'no': ")
    if restart == "no":  # Handle case insensitivity
        continue_bidding = False 
    elif restart == "yes":
        print("\n" * 20)  # Clear the screen

# Call the function after bidding is complete
find_highest_bidding(bidding_dictionary=bids,bid_amount=amount)
