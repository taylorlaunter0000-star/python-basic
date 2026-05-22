# #approach 1 
# import mymodule 
# mymodule.greeting("Basic import , without alias ")

# #approach 2 
# import mymodule as m 
# m.greeting("Alias for module ")


# #approach 3 (only one thing not all)
# from mymodule import greeting
# greeting("Only one function")

import Calculator as c
while True:
    print("-----------Calculator Menu------------")
    print('1. Addition \n 2.Subtract \n 3.Multiplication \n 4.Division \n 5.Exit')
    operation = int(input("Enter number for operation : "))
    if operation == 5:
        break
    
    a = int(input("Enter first number : "))
    b = int(input("Enter second number : "))
    
    if operation == 1:
        c.add(a,b)
    
    elif operation == 2:
        c.sub(a,b)
        
    elif operation == 3:
        c.mul(a,b)
        
    elif operation == 4:
        c.div(a,b)