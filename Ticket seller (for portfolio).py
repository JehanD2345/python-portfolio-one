input("Hello, I am the ticket seller, tickets cost $12.99 each ")
name = input("Please enter your name: ")
age = int(input("Please enter your age: "))
if age <13:
    print("you are too young to watch a movie")
else:
    ticket_quantity = int(input("How many tickets would you like to purchase?"))
    purchase = print("It will cost you $", (ticket_quantity * 12.99))
    confirm = input("Would you like to confirm your purchase? (y/n)")

if confirm == "y":
    print("Thank You", name, "for purchasing", ticket_quantity, "tickets, has been completed")
else:
    print("your purchase has been cancelled")
