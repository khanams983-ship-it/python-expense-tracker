expenses=[]

while True:
    Expenses_name= input("Enter expense name: ")
    Amount= float(input("Enter an amount: "))
    Category= input("Enter category: ")

    # store the expenses

    expense={
        "name": Expenses_name,
        "amount": Amount,
        "category": Category
    }

    expenses.append(expense)
    choice= input("Add another expense ? Yes/No: ")

    if choice.lower()=="no":
        break
    elif  choice.lower()=="yes":
         continue
    else:
         print("Please enter yes or no")
        

print("\nYour expenses: ")

total=0

for expense in expenses:
        print("Expense: ", expense["name"])
        print("Amount: ",expense["amount"])
        print("category: ",expense["category"])

        total+= expense["amount"]

print("-----------------------------")
print("Total bill: ",total)

