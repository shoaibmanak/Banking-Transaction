import colorsys

name=str(input('Enter Account Holder Name: '))
password=int(input('Enter Account Password: '))
 
if name =='Shoaib' and password == 12345678:
    print("Login Successfully",name)
    balance=10000
    name='Shoaib'
    account_number=12345678
    while True:
     print("=== Welcome HBL Bank Dashboard ===")
     print("1:Check Your Balance")
     print("2:Deposit Balance")
     print("3:Payout Balance ")
     print("4:See Your Account Limit:")
     print("5:Get Loan From HBL Bank Account")
     print("6:Create New Account")
     print("7:Exist")
     choice=int(input('Enter Your Choice: '))
     match choice:
      case 1:
       print("Account Holder Name:",name)
       print("Account Number:",account_number)
       print("Account Balance:",balance)
      case 2:
       amount=int(input("Enter Deposit Amount: "))
       balance+=amount
       print("Deposit Amount Successfully")
       print("After Deposit Balance:",balance)
      case 3:
       payout=float(input("Enter Payout Amount: "))
       if payout<=balance:
         balance-=payout
         print("Payout Money Successflly And In Pending")
         print("After Payout Money Remaing Balance: ",balance)
      case 4:
         if balance >=1000:
           print("Your Account Limit is $50000 Per Day:")
         elif balance <=100:
           print("Your Account limit $500 per Day")
         else:
           print("Balance is Insuffcient and Deposit Balance Now For More Account Features:")
      case 5:
         balance2=4000
         if balance >=1000:
           
           print("You are Eligible For Loan")
           name2=input("You Want Get Loan..? (Yes/No): ")
         if name2.lower() == "yes":
           balance += balance2
           print("Congradulation 4000 Laon Added In Your Account")
           print("Please Remember Per Day Loan Price Increase 10 PKR And Per Weak 700 PKR")
         else:
           print("Enter valid Number:")
      case 6:
          print("1:Create HBL Bank Account")
          print("2:Login Account")
          print("3:Exist")
          choice=input('Enter Your Choice')
     match choice:
      case 1:
          name=input('Enter name')
          email=str(input('Enter Email'))
          cnic=int(input('Enter CNIC'))
          if name == "Shoaib " and email == "Shoaib@gmail.com ":
           print("Your Account Is Created" , name)
           print("This is your Account Number :34234 ")
          else:
           print("Your Account Is No Created Please Enter Information Again")
      case 7:
         print("Thanks For Using HBL Bank Account:")
         break
      case _ :
         print("Enter Valid Choice:")
     
elif name =="Sehran" and password == 12345678:
    print("Detecting Your Account Hacking Some One Please Change Your Password and inform These Number 1930",name)
else:
    print("Please Enter Valid Name or Password")
