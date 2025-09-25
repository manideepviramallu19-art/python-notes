#example for int data type
val1=int(input("Enter val1:  "))
val2 =int(input("Enter val2:  ")) 
print ("val1+val2=",val1+ val2) #addition
print ("val1-val2=",val1- val2) #subtraction
print ("val1*val2=",val1* val2) #multiplication
print ("val1/val2=",val1/ val2) #division
value1=float(input("enter value1:  "))
value2=float(input("enter value2:  "))
print ("value1+value2=",value1+ value2) #addition
print ("value1-value2=",value1- value2) #subtraction
print ("value1*value2=",value1* value2) #multiplication
print ("value1/value2=",value1/ value2) #division
#example for string data type
#concatenation of two strings
first_name=input("enter first name:  ")
last_name=input("enter last name:  ")
print ("full name:", first_name+ "  "+last_name)
#string length
print ( "length of string:" ,len(first_name))
# string slicing
print(" Sliced name(first 3 chars): ", first_name[ :3 ])
print("string to upper case:"  ,first_name.upper())
print("string to lower case:"  ,first_name.lower())
#swap case
print("string swap case:" ,last_name.swapcase())
