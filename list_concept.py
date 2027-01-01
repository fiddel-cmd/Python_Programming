#List declaration - method 1
developer = ['Fiddel',20,'Python']

# method 2 of creatind a list
name =  'Fiddel'
result = list(name)
print(result)

# To find how many values are in the list
result2  =  len(name)
print(result2)

#Using indexing to add a new element in the list.
List = ['Hello','World','!']
List[-1] = '@Fiddel'

# del function used to delete an element in the list
del List[-1]

# in function to check if their in an element which you want in the list.
check = 'Hello' in List
print(check)
print(List)

#List inside another list
developer = ['Fiddel',20,['Pyhton','java','bash']]

#Unpacking a list inside a list
name ,age,*rest = developer
print(name)
print(age)
print(rest)

# List slicing 
number = [1,2,3,4,5,6,]
result3 = number[1:5]
print(result3)

#if you want only even nmber in the list
print(number[1::2])

# if you need prime numbers
print(number[0::2])

#Methods used in list
# Append - used to add element at the end of the list.
number.append(6)
print(number)

#Append can also be used to add another list on an existing list.
new_number = [7,8,9,10]
number.append(new_number)
print(number)

# Extend method can be used to add mutiple element at the end of an exsting element.
number.extend(new_number)
print(number)

# insert method - used to insert an element at a specific section.
# take two parameter x - the position and y - the element to insert
#insert(x,y)
student_name = ['Fiddel','Linus','Daisy']
student_name.insert(1,"Omondi")
print(student_name) 

#Remove method - remove an element from a list.
#Takes the parameter as the element you wanted to remove
student_name.remove('Linus')
print(student_name)

#pop method - used to remove an element at a specific point
student_name.pop(0)
print(student_name)

#Note: remove use the element inside the list while pop uses index.
# for pop if you do provide an index the lst element is removed.

#clear method - used for clearing a list
student_name.clear()
print(student_name)

# sort method is used to arrange a list.
num = [2,6,7,3,5,1,4]
alp = ['c','b','d','a']
alp.sort()
num.sort()
print(num)
print(alp)

#sorted method - act the same as sort but generate a new list rather modifing the original list
sorted_number = sorted(num)
print(sorted_number)

#reverse method - used to turn a list upside down 
num.reverse()
print(num)

#index method -  used to check an element in a list is at what index
animals = ['Lion','Eagel','Bear','Tiger']
result4 = animals.index('Bear')
print(result4)