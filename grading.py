print("Enter your marks: ")

markOne = int(input())

markTwo = int(input())

markThree = int(input())

markFour = int(input())

total = markOne+markTwo+markThree+markFour

average = total/4

if average>= 91 and average<=100:
    print("You have a Grade A1")
    
elif average>=81 and average<91:
    print("You have a Grade A2")

elif average>=71 and average<81:
    print("You have a Grade B1")
    
elif average>=61 and average<71:
    print("You have a Grade B2")
    
elif average>=51 and average<61:
    print("You have a Grade C1")
    
elif average>=41 and average<51:
    print("You have a Grade C2")
    
elif average>=31 and average<41:
    print("You have a Grade D1")
    
elif average>=21 and average<31:
    print("You have a Grade D2")
    
elif average>=11 and average<21:
    print("You have a Grade E1")
    
elif average>=0 and average<11:
    print("You have a Grade E2")

else:
    print("Invalid input")