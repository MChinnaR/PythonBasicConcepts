print("Chinna is learning python")
print("-------------Strings------------------")
#Inbuilt methods present in Strings
print('Hello words')# We can use both double quote or single quote to print the string
print("""chinna
      hello worlds""")#multi line
name="chinna"
print('My name is {}'.format(name))#Pass the varible to string using formater 
print(f'My name is {name}') #Keeping directly in the string
name="Hello world"
print(name[1])#Access the character using index
print(name[6:])#slicing the sentense
print(name[::2])#slicing the sentense and skipping every 2 chars
name=name.replace('l','c')
print(name.upper())
print(name.lower())
name="Hello world"
print(name.find('world'))
print(name.count('world'))#we can use for char and also strings
print("-------------Numbers------------------")

num=100
#+,-,/,*,% same as java
#// → rounding the returned value
#** → power of the value 3 ** 2 (3^2)
#abs(-3) → Removing the sign of the value
#round(value:ndigits) → Round the value, ndigits → after . from which digit needs to be considered.

print("-------------List------------------")
#List allows hetero genious elements
#It is mutable
list=['1','a','chinna',1.0]
print(list)
list.insert(3,'reddy')
print(list)
list.remove('reddy')
print(list)
list.reverse()
print(list)

print("-------------Dictionary------------------")

employee={'name':'chinna','age':30}
print(employee)
for key in employee:
    print(key)
    print(employee[key])
for key, value in employee.items():
    print(key,value)


