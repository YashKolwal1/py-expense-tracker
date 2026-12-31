# a = input("Do you want to Use Expense Tracker (y/n): ")

def search_track(num):
    match num:
        case 1: 
            Exp_name = input("Enter Expense Name: ")
            Check_Exp_name = f"Expense Name: {Exp_name}\n"

            with open("exp_store.txt") as f:
                lines = f.readlines()

            print("Mathed Expenses names below: ")
            for i in range(0,len(lines)-1):
                if(Check_Exp_name==lines[i]):
                    record_no = (i//4)+1
                    print(f"Transaction No: {record_no} ~ {Exp_name}")
                    print(f"{lines[i+1]}{lines[i+2]}{lines[i+3]}")
        # Case 2
        case 2: 
            Exp_Amount = input("Enter Expense Amount: ")
            Check_Exp_Amount = f"Expense Amount: {Exp_Amount}\n"
        
            with open("exp_store.txt") as f:
                lines = f.readlines()
        
            print("Mathed Expenses Amount below: ")
            for i in range(0,len(lines)-1):
                if(Check_Exp_Amount==lines[i]):
                    record_no = (i//4)+1
                    print(f"Transaction No: {record_no} ~ {Exp_Amount}")
                    print(f"{lines[i-1]}{lines[i+1]}{lines[i+2]}")
        # Case 3
        case 3: 
            Exp_Category = input("Enter Expense Category: ")
            Check_Exp_Category = f"Expense Category: {Exp_Category}\n"
                
            with open("exp_store.txt") as f:
                lines = f.readlines()
                
            print("Mathed Expenses Category below: ")
            for i in range(0,len(lines)-1):
                if(Check_Exp_Category==lines[i]):
                    record_no = (i//4)+1
                    print(f"Transaction No: {record_no} ~ {Exp_Category}")
                    print(f"{lines[i-2]}{lines[i-1]}{lines[i+1]}")
        # Case 4
        case 4: 
            Exp_Category = input("Enter Expense Category: ")
            Check_Exp_Category = f"Expense Category: {Exp_Category}\n"
                        
            with open("exp_store.txt") as f:
                lines = f.readlines()
                        
            print("Mathed Expenses Category below: ")
            for i in range(0,len(lines)-1):
                if(Check_Exp_Category==lines[i]):
                    record_no = (i//4)+1
                    print(f"Transaction No: {record_no} ~ {Exp_Category}")
                    print(f"{lines[i-2]}{lines[i-1]}{lines[i+1]}")


# Main Tracker ~~~~~
def tracker():
    try:
        a = int(input("== EXPENSE TRACKER ==\n1. Add Transaction\n2. View all Transaction\n3. View Summary\n4. Delete Transaction\n5. Update Transactions\n6. Search a Transaction\n7. Exit\nChoose an Option: "))
    except Exception as e:
        print(e)
    else:
        match a:
            case 1:
                name = input("Enter Expense Name: ")
                amount = input("Enter Amount of expenditure: ")
                category = input("Enter category of expense: ")
                date = input("Enter date of expenditure: ")

                with open("exp_store.txt", "a") as f:
                    f.writelines(f"Expense Name: {name}\n")
                    f.writelines(f"Expense Amount: {amount}\n")
                    f.writelines(f"Expense Category: {category}\n")
                    f.writelines(f"Expense Date: {date}\n")
            # case 2
            case 2:
                with open("exp_store.txt") as f:
                    all_expenses = f.readlines()
                    exp_no = 1
                    for i in range(0,len(all_expenses)-3):
                        if(i%4==0):
                            print(f"Transaction No: {exp_no}\n{all_expenses[i]}{all_expenses[i+1]}{all_expenses[i+2]}{all_expenses[i+3]}")
                            exp_no = exp_no + 1

            # case 3
            case 3:
                print("==== EXPENSES SUMMARY ====")
                with open("exp_store.txt") as f:
                    lines = f.readlines()
                    exp_count = 0
                    total_exp = 0

                    highest_exp = 0
                    highest_exp_no = 0
                    lowest_exp = int(lines[1][16:len(lines[1])-2])
                    lowest_exp_no = 0
                    for i in range(0,len(lines)-1):
                        if(i%4==0):
                            exp_count = exp_count + 1
                            total_exp = total_exp + int(lines[i+1][16:len(lines[i+1])-2])

                            if(int(lines[i+1][16:len(lines[i+1])-2])>highest_exp):
                                highest_exp = int(lines[i+1][16:len(lines[i+1])-2])
                                highest_exp_no = exp_count

                            if(int(lines[i+1][16:len(lines[i+1])-2])<lowest_exp):
                                lowest_exp = int(lines[i+1][16:len(lines[i+1])-2])
                                lowest_exp_no = exp_count


                    print(f"Total Transactions = {exp_count}")
                    print(f"Total Expenses = {total_exp}$")
                    print(f"Highest Expense: Transaction Number = {highest_exp_no}, Amount = {highest_exp}$")
                    print(f"Lowest Expense = Transaction Number = {lowest_exp_no}, Amount = {lowest_exp}$")


                
                pass
            # case 4
            case 4:
                to_delete = int(input("Enter the number of transaction to delete: "))
                dell = (to_delete-1)*4
                with open("exp_store.txt") as f: 
                    lines  = f.readlines()

                    if 0 <= dell<= len(lines):
                        del lines[dell: dell+4]

                        with open("exp_store.txt", "w") as f:
                            f.writelines(lines)
                        print(f"Transaction no. {to_delete} Deleted")
                    else:
                        print("Invalid Transaction number")
            # case 5
            case 5:
                to_update = int(input("Enter the number of transaction to update: "))
                upp = (to_update-1)*4
                with open("exp_store.txt") as f:
                    lines = f.readlines()

                    if 0<= upp <= len(lines):
                        name = input("Enter Expense Updated Name Name: ")
                        amount = input("Enter Updated Amount of expenditure: ")
                        category = input("Enter Updated category of expense: ")
                        date = input("Enter Updated date of expenditure: ")

                        with open("exp_store.txt", "w") as f:
                            lines[upp: upp+4] = [
                                f"Expense Name: {name}\n",
                                f"Expense Amount: {amount}\n",
                                f"Expense Category: {category}\n",
                                f"Expense Date: {date}\n"
                            ]

                            f.writelines(lines)
                        print(f"Transaction No. {to_update} Updated")
                    else:
                        print("Invalid Transaction Number")
            # case 6
            case 6:
                search_opt = int(input("Choose your way to search:\n1. By Expense Name\n2. By Expense Amount\n3. By Expense Category\n4. By Expense Date\n Enter Option: "))
                search_track(search_opt)
            # case 7
            case 7:
                print("Thanks for Using me")
                return
            
tracker()
# if(a.lower()=="y"):
#     True