bill = float(input("enter the bill amount : "))
amount_paid = float(input("paid amount"))
if bill > amount_paid:
    due = bill - amount_paid
    print('you have to pay', due)
else :
    due = amount_paid - bill
    print("you will get money back " , due)