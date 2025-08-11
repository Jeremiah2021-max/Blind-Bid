#bidding auction

#people dictionary
everyone = {}
loop_questions = False

#checking the bids check
def check_bids(bid_no):
    empty_value = 0
    namez = ""
    for items in everyone:
        if empty_value < everyone[items]:
            empty_value = everyone[items]
            namez = items
    print(f'''
-----------------------------------------------------
{namez} won with the bid amount of ${empty_value}.''')



#while loop for another player
while not loop_questions:
    name = input("Enter your name: ")
    bid = int(input("Enter the sum: $"))
    everyone[name] = bid
    again = input("There's another person that want's to bid? 'Yes' or 'No': ").lower()
    if again == 'no':
        loop_questions = True
        check_bids(everyone)

