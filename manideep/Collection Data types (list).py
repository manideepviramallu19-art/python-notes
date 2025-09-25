# Fruits
fruits=['apple','banana','mango']

#Adding an Element
fruits.append('orange')
print(fruits)

#Remove an element from the list
fruits=['apple','banana','mango','grapes']
fruits.remove('banana')
print(fruits)

#Changing an element
fruits [1]='grapes'
print(fruits)

#Access elements from a list
fruits=['apple','banana','mango','grapes','orange']
print(fruits[0])
print(fruits[-1])

#Sort the list
numbers=[5,3,2,7,8]
numbers.sort()
print(numbers)

#slicing
fruits=('apple' ,'banana', 'mango' , 'grapes' , 'orange' )
print(fruits[1:3])
print(fruits[:3])
print(fruits[2:])
print(fruits[::2])
print(fruits[::-1])


#count method
numbers=(1,2,3,2,1,2,)
count_2=numbers.count(2)
print(count_2)

#index method
fruits=('apple' ,'banana', 'mango' , 'grapes' , 'apple' )
index_apple=fruits.index('apple')
print(index_apple)