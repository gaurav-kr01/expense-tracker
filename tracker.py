amount = input("enter the expense: ")
category = input("enter the category: ")
note = input("enter the note: ")

# Using an f-string makes it much easier to read and adds the newline (\n)
with open("expense.txt", "a") as file:
    file.write(f"{amount},{category},{note}\n")

print("\nExpense saved successfully in file!")
with open("expense.txt","r") as file:
    for line in file:
        amount,category,note = line.strip().split(',')
        print("--- Expense Details ---")
        print(f"Amount:   {amount}")
        print(f"Category: {category}")
        print(f"Note:     {note}")
        print("----------------------")