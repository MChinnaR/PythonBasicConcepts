f=open('Functions.py') 
#If we are using this method to read the file we have to explicitly call the close method
print(f.readlines())
print(f.mode) #defaut mode is read
f.close()
print(f.closed)

'''Key Points to Remember
Context Manager: Using with automatically takes care of closing the file after its block of code is executed, preventing resource leaks.
Error Handling: You can use try-except blocks to handle potential I/O errors (e.g., file not found).
Mode Selection: Make sure to choose an appropriate mode based on the required operation (reading or writing).
'''
with open('Functions.py','r') as f: # we no need to mention the close method
    print(f.readline())
    print(f.read(10))
    for line in f:
        print(line,end='') #end we are using here to avoid the extra next line

with open('new.txt','a') as f:
    f.write('hello')
    f.writelines("world! ")