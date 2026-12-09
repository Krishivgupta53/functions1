def greet_customers():
    print("welcometo my lemonade stand")
    print("fresh lemonade,made just for you")

greet_customers()

price_per_cup=float(input("ENTER THE  PRICE OF ONE CUP IN DOLLARS:  "))
numbers_of_cup_sold=int(input("ENTER THE NUMBER THE CUPS SOLD:   "))

def calculate_total(price,cup):
    total=price*cup
    return total
total_cost=calculate_total(price_per_cup,numbers_of_cup_sold)

rounded_total=round(total_cost,2)
print("total_cost",rounded_total)

amount_paid=float(input("Enter the amount paid by the customer  "))

def calculate_change(paid,total):
    change=paid-total
    return change

change_due=calculate_change(amount_paid,rounded_total)
rounded_change=round(change_due,  2)

def thank_you_message(cups):
    if cups >=5:
        return "Wow big order,thank you for your support"
    else:
        return "thank you for stoping by the stand"
closing_message=thank_you_message(numbers_of_cup_sold)

print("")
print("==============lemon stand recipt==============")
print("price per cup",price_per_cup)
print("number of cups sold",numbers_of_cup_sold)
print("total cost",total_cost)
print("amount paid",amount_paid)
print("change due",change_due)
print(closing_message)
print("==============================================")
     
    

