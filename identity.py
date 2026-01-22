x = 10

if (type(x) is int):
    
    print(True)
    
else:
    
    print(False)
    
x = 10.7

if (type(x) is not float):
    print(True)
else:
    print(False)
    
    
x = 20
y = 20

if (x is y):
    print("They are the same value")
    
y = 30

if (x is not y):
    print("They are both different values")