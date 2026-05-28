#loops
# 6 types of loops
# for,while,range,break,continue,pass
#FOR-LOOP
#dictionary prints keys in for loop

'''a=[10,20,30,40,50]
for i in a:
    print(i)'''

 #ouput in single line
'''a=[10,20,30,40,50]
for i in a:
    print(i,end=" ")'''
#5 times iterated
'''a=[10,20,30,40,50]
for i in a:
    print(a)'''
#for datatype
'''a=[10,20,30,40,50]
for i in a:
    print(i)
print(type(a))
print(type(i))'''


'''a=[10,20,30,40,50]
for i in a:
    print(i)
    print(type(a))
    print(type(i))'''

#TUPLE
'''a=(4,5,6,7,8)
for i in a:
    print(i)
    print(type(a))
    print(type(i))'''
#SETS
'''a={10,20,30,40,50}
for i in a:
    print(i)
    print(type(a))
    print(type(i))'''
#DICTIONARIES
'''a={"year":2026,"month":"may","date":16}
for i in a:
    print(i)#prints only keys
    print(type(a))
    print(type(i)
for i in a.keys():
    print(i)
for i in a.values():
    print(i)
    print(type(a))
    print(type(i)
for i in a.items():
    print(i)
    print(type(a))
    print(type(i)'''
#tasks
'''a=["codegnan","code","python"] #o/p:["CODEGNAN","CODE","PYTHON"]
b=[]
for i in a:
    b.append(i.upper())
print(b)'''

'''b=str(a)
c=b.upper()
print(c)'''

#WHILE-LOOP
'''a=10
while a<2:
    print(a)'''

'''a=10
while a>1:
    print(a)'''


'''a=10
while a>1:
    print(a)
    a=a-1'''

'''a=10
while a>1:
    a=a-1
    print(a)'''

'''a=10
while a>1:
    a=a-1
print(a)'''

'''a=10
while a>=1:
    print(a)
    a=a-1'''

'''a=20
while a>5:
    print(a)
    a-=1'''

#social media login
'''while True:
    username=input("username")
    password=int(input("enter the password"))
    if username=="pooja":
                 if password==1234:
                     print("Login successful")
                 else:
                     print("Invalid password")
    else:
        print("Invalid username")'''

#cake name and price printing
'''while True:
    cake=input("Enter the cake name")
    if cake=="Redvelvet":
        print(1000)
    elif cake=="Butterscotch":
        print(600)
    elif cake=="chocoalmond":
        print(800)
    elif cake=="choccolate":
        print(400)
    else:
        print("Sorry cake is not available")'''


#range()
#the range function returns a sequence of numbers,starting from zero by default and increments by one by one and stops before a specified number
#start-stop-step
'''
for i in range(15):
    print(i)'''

'''for i in range(16):
    print(i)'''

'''for i in range(5,20):
    print(i)'''


'''for i in range(0,30,3):
    print(i)'''

'''for i in range(2,20,2):
    print(i)'''

'''for i in range(5,50,5):
    print(i)'''

#tasks
#grade
'''while True:
    marks=int(input("Enter the marks"))
    if marks in range(91,101):
        print("Grade A")
    elif marks in range(81,91):
        print("Grade B")
    elif marks in range(71,81):
        print("Grade C")
    elif marks in range(50,71):
        print("Grade D")
    else:
        print("FAIL")'''

#break,continue and pass
#break: break statement is used to terminate the entire loop
#continue:continue statement is used to skip the current iteration and rest of the code will continue
#pass:a pass is a null statement it does nothing but syntactically we need

#BREAK
'''a=10
while a>1:
    print(a)
    a=a-1
    if a==5:
        break'''

'''a=10
while a>1:
    a=a-1
    if a==5:
        break
    print(a)'''

'''for i in range(21):
    if i==14:
        break
    print(i)'''

'''a="python"
if a=="h":
    break
print(a)'''

'''a="python"
for i in a:
    print(i)'''

'''a="python"
for i in a:
    if i=="h":
        break
    print(i)'''
#CONTINUE
'''a=20
while a>5:
    print(a)
    a=a-1'''

'''a=20
while a>5:
    print(a)
    a=a-1
    if a==10:
        continue
    print(a)'''

'''a=20
while a>5:
    a=a-1
    if a==10:
        continue
    print(a)'''

'''for i in range(15):
    if i==9:
        continue
    print(i)'''

#PASS
'''a=25
while a>1:
    print(a)
    a=a-1
    if a==15:
        pass'''
'''
for i in range(15):
    if i==10:
        pass
    print(i)'''

#-----------------------------------------------------------APPLICATION BUILDING-----------------------------------------------------------------------------
#ATM
'''card=input("Enter the card name: ")
password = int(input("Enter the password: "))
balance=100000
if card=="c":
    print("Welcome Priya") 
    if password==1234:
        while True:
            print("1. Balance\n")
            print("2. Withdraw\n")
            choice=int(input("Enter your choice: "))
            if choice==1:
                print("Balance is:", balance)
            elif choice==2:
                amount=int(input("Enter amount for withdraw: "))
                if amount<=balance:
                    balance=balance-amount
                    print("Withdrawal successful")
                    print("Remaining Balance is:", balance)
                else:
                    print("Insufficient balance")
            else:
                print("Invalid choice")
    else:
        print("Incorrect password")
else:
    print("Invalid user")'''


'''while True:
    card=input("Enter the card name")
    pwd=1234
    balance=100000
    if card=="c":
        print("Welcome Priya")
        password=int(input("Enter the password"))
        if password==pwd:
            print("Enter your choice: 1.Balance\n 2.Withdrawl")
            choice=int(input("Enter your choice"))
            if choice==1:
                print("1.Balance is",balance)
            elif choice==2:
                amount=int(input("Enter amount to withdraw"))
                if amount>=balance:
                    amount=balance-amount
                    print("Amount after withdrawl is",amount)
                else:
                    print("Insufficient balance")
            else:
                print("Invalid choice")
        else:
            print("Incorrect password")
    else:
        print("Invalid card")'''
            
                  
                    
                    

