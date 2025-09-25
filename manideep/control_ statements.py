#control statements in python

#1. The IF statement
score = 95
if score > 90:
    print("The IF Statement")
    print("Excellent! you've earned an A.\n")

# 2. The IF-ELSE Statement
num = 17
if num % 2 == 0:
    print("The IF-ELSE Statement")
    print(f"{num} is an even number.\n")
else:   
    print("The IF-ELSE Statement") 
    print(f"{num} is an odd number.\n")
            
               
marks = int(input("enter marks:"))
if marks > 90:
    print("grade A")
elif marks>80:
    print("grade B")
elif marks>50:
    print("grade C")
else:
    print("fail") 

#3.The IF-ELIF-ELSE Statement (chained conditionals)
score = 78

if score > 90:
    grade = "A"
elif score > 80:
    grade = "B" 
elif score > 70:
    grade = "C"
elif score > 60:
    grade = "D"
else:
    grade = "F"
print("The IF-ELIF-ELSE Statement")
print(f"A score of {score} gets a grade of {grade}.")
print(f"A score of"+str(score)+" gets a grade of "+grade+ ".\n")
 
 # #4. Nested IF-ELSE Statements
 # num = 48
if num > 0:
    if num > 25:
        if num > 50:
            if num >75:
                print("The Nested IF-ELSE Statements")
                print(f"{num} is greater than 75.\n")
            else:
                print("The Nested IF-ELSE Statements")
                print(f"{num}is not greater than 50.\n")
        else:
             print("The Nested IF-ELSE Statements")
             print(f"{num}is not greater than 25.\n")
    else:
        print("The Nested IF-ELSE Statements")
        print(f"{num}is not greater than 0.\n") 
        

     