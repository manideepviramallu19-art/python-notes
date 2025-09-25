numbers =[1,3,5,7,10,8]
for num in numbers:
    if num % 2==0:
        print("first even number found :",num)
        break 
    print(num)

else:
    print("no even number found")

while True:
    user_input = input("enter 'exit' to stop :")
    if user_input =='exit' :
        print("exiting loop ...")
        break
    print("you entered:" , user_input)



    
