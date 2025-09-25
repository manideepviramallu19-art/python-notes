# num = int(input("enter a number:  "))
# count=0 
# for i in range(1,num+1):
#     if(num%i==0) :#13%1==0,13%2==0,13%3==0
#         count+=1 #count=1,count=2
# if(count==2):
#    print("the given number is a prime number")
# else:
#    print("the given number is not a prime number")

# def square(x):
#     return x*x
# numbers=[1,2,3,4,5]
# squared=list(map(square,numbers)) 
#     return x%2==0
# numbers=[1,2,3,4,5,6]
# even_numbers=list(filter(is_even,numbers)) 
# print(even_numbers)

from functools import reduce
def add(x,y):
    return x+y
numbers=[1,2,3,4,5]
sum_numbers=reduce(add,numbers) 
print(sum_numbers)