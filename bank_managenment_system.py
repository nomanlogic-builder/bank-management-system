               # bank management system


all_customers = []
num_customers = int(input("Enter the number of costumers : "))

for i in range(num_customers):
    name = input("Enter the name of customer  : ")

    while True:
        account_number = int(input("Enter the account number of customer : "))
        found = False

        for customer_details in all_customers:
            if account_number == customer_details["account_number"]:
                found = True
                print("The account number already exists ")
                break

        if not found:
            break

    pin = int(input("Enter the pin : "))
    while True :
       limit = False 
       initial_balance = float(input("Enter the initial balance : "))
       if initial_balance >= 0 :
          limit = True

       if limit  :
        break
        


    customer_details = {
        "name": name,
        "account_number": account_number,
        "pin": pin,
        "balance": initial_balance,
        "transaction_history" : []
    }

    
    all_customers.append(customer_details)

print(all_customers)


# login account

choice = input("want to login account YES / NO ")

if choice.lower() == "yes":
    while True:
        logout = False
        account_num2 = int(input("Enter the account number to login : "))
        found = False

        for customer_details in all_customers:
            if account_num2 == customer_details["account_number"]:
                while True : 
                 pin2 = int(input("Enter the pin : "))

                 

                 if pin2 == customer_details["pin"]:
                    print("login successful", customer_details)
                    found = True
                    deposit_money =  0
                    withdraw_balance = 0
                    while True :
                        
                        print("----bank management system-----")
                    
                        print("1 : check balance ")
                        print("2 : deposit money ")
                        print("3 : withdraw money ")
                        print("4 : change pin ")
                        print("5 : Account details ")                       
                        print("6 : transfer Money")
                        print("7 : logout")

                    

                        choice =int( input("Enter your choice : "))
                        if choice == 1:
                           print("Your current balance is : " , customer_details["balance"])
                        elif choice == 2 :
                         
                         deposit_money = float(input("Enter the balance : "))

                         if deposit_money > 0:
                            new_balance = deposit_money + customer_details["balance"]
                            customer_details.update({"balance": new_balance})
                            customer_details["transaction_history"].append({"deposit": deposit_money})
                           
                            print(customer_details)

                         else:
                           print("incorrect figure")

                        elif choice == 3:
                           
                           withdraw_balance = float(input("Enter the withdraw balance : "))
                           
                           if withdraw_balance <= customer_details["balance"] and withdraw_balance > 0 :
                            new_balance2 = customer_details["balance"] - withdraw_balance
                            customer_details.update({"balance": new_balance2})     
                            customer_details["transaction_history"].append({"withdraw": withdraw_balance})
                                                                        
                            print(customer_details)
                            
                           else:
                            print("balance is out of range ")

                        elif choice == 4 :
                           while True:
                                    pin2 = int(input("Enter the pin "))
                                    pin_true = False
                                    if pin2 == customer_details["pin"] :
                                       change_pin = int(input("Enter the new pin : "))
                                       while True :
                                        confirm_pin = int(input("Confirm your pin : "))
                                        
                                        if confirm_pin == change_pin:
                                           pin_true = True
                                           
                                           customer_details.update({"pin" : confirm_pin})
                                           print(customer_details)
                                           break
                                        else:
                                           print("incorrect confirm pin ")
                                               
                                        if pin_true :
                                           break
                                    else :
                                       print("This is not correct pin of this user")
                           
                                    if pin_true :
                                      break

                        elif choice == 5 : 
                          print(customer_details["transaction_history"])


                        elif choice == 6 :
                           
                           receiver_account = int(input("Enter the account number to transfer money : "))
                           if receiver_account != customer_details["account_number"]:
                              receiver_found = False
                              for receiver_details in all_customers :

                                 if receiver_account == receiver_details["account_number"]:
                                    receiver_found = True
                                    transfer_money = int(input("Enter the transfer balance : "))
                                 
                                    if transfer_money <= customer_details["balance"] and transfer_money > 0 :
                                       new_balance = customer_details["balance"] - transfer_money 
                                       new_balance2 = receiver_details["balance"] + transfer_money
                                       customer_details.update({"balance" : new_balance})
                                       receiver_details.update({"balance" : new_balance2})
                                       customer_details["transaction_history"].append({"transfer" : transfer_money,"to" : receiver_account})

                                       print(customer_details)
                                       print(receiver_details)
                                       print("Transfer of money is successful ")
                                       break

                                    else :
                                       print("insufficient balance ")                         
                              
                              if receiver_found == False :  
                                 print("Receiver account not found")    

                                   
                           else :
                              print("Its your own account")                                              
                        elif choice == 7 :
                           print("logout ")

                           logout = True
                           break 
                        else :
                           print("invalid choice")
               
                 if logout :
                  break

        if logout:
            break   

    
