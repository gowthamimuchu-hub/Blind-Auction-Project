from art import logo
print(logo)

name = input("What is your name?")
bid = int(input("What is your bid?"))
others = input("Are there any other bidders? Type 'yes' or 'no': ")

bids = {}

while others == "yes":
      print("\n "* 20)
      name =  input("What is your name?")
      bid= int(input("What is your bid?"))
      bids[name] = bid
      others =  input("Are there any other bidders? Type 'yes' or 'no': ")

else :
       print("bidding completed")

highest_bid = 0
winner = ""
for bidder in bids:
    if(bids[bidder]) > highest_bid:
        highest_bid = bids[bidder]
        winner = bidder
print(f"The winner is {winner} with highest bid = {highest_bid}")