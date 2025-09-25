for i in range (1,19):
    for j in range (1,19):
        print(i,"+",j,"=", i+j)

#simple count 
for i in range (100):
    print (i)  

#even numbers 
for i in range (2,200,2):
    print(i)

# electricity bill
unit = int(input("enter nuber of units:  "))
if unit <= 100:
    rate = 5
elif unit <= 200:
    rate = 7
else: 
    rate = 10
total_bill = unit * rate  
print(f"Rate per unit : $(rate)")
print(f"Total bill amount: ${total_bill}")