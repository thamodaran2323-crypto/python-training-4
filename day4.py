"""#1.ATM withdrawal system

amount=int(input("Enter the amount to withdraw:"))
balance=5000


while(balance>=amount):
    balance=balance-amount
    print(balance)
    choice=int(input("Enter 1 to withdraw and 0 to exit:"))
    if choice==0:
        print("Stopped")
        break
    elif(balance<=0):
        print("Insufficient balance")
    else:
        amount=int(input("Enter the amount to withdraw:"))
        pass"""
#2.i)Factorial for 
n=int(input("Enter num:"))
i=1
fact=0
for i in range(n):
    fact+=n*n-i
print(fact)
#ii)
#3.palindrome




        
        
        
    
