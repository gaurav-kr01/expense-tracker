while True:
    print("\n....Expense Tracker....") 
    print("1. Add expenses")
    print("2. View Expenses")
    print("3. Exit")
    print("4. total expense")

    choice = input("Enter the choice (1, 2, 3,4): ")

    if choice == "1":
        amount = input("Enter the amount you spend: ")
        category = input("Enter the category: ")
        note = input("Enter the note: ")   

        with open("expense.txt", "a") as file:
            file.write(f"{amount},{category},{note}\n")

        print("✅ Expense added successfully")
    
    elif choice == "2":
        print("\n.......All Expenses....")
        try:
            with open("expense.txt", "r") as file:
                for line in file:
                    amount, category, note = line.strip().split(",")
                    print("Amount   :", amount)
                    print("Category :", category)
                    print("Note     :", note)
                    print("---------------")
        except FileNotFoundError:
            print("No expenses found yet")
        
    elif choice == "3":
        print("Exiting Expense Tracker 👋")
        break

    elif choice == "4":
        print("\n total money spend")
        try:
            total = 0
            with open("expense.txt","r") as file:
                for line in file:
                    amount,_,_= line.strip().split(",")
                    total = total +float(amount)
            
            print(f"total expense {total}")
        except FileNotFoundError:
            print("data not exist")
        
        except ValueError:
            print("enter the suitable values")

    

    else:
        print("❌ Wrong input, please choose 1, 2 ,3 or 4")
