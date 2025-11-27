
p1 = print ("==================== \nArea Calculator 📐\n====================")
p2 = print("1) Triangle\n2) Rectangle\n3) Square\n4) Circle\n5) Quit")
as1= int(input("Select the shape "))
while as1 != 5:
    if as1 == 1:
     h= int(input("Enter your height: "))
     b= int(input("Enter your base: "))
     print("The triangle area is:", b*h/2)
    elif as1 == 2:
        l= int(input("Enter your length: "))
        w= int(input("Enter your width: "))
        print("The Rectangle area is:=" , w*l )
    elif as1 == 3:
     s= int(input("Enter your Side: "))
     print("The Square area is:=" , s*s )
    elif as1 == 4:
        r= int(input("Enter your Radius: "))
        print("The Circle area is:=" , r*r*3.14)
    elif as1 == 5:
        print("Closing program...")
        quit()
    else:
        print("Invalid option. Try again.")
    print("\n====================")
    print("1) Triangle\n2) Rectangle\n3) Square\n4) Circle\n5) Quit")
    as1 = int(input("Select the shape: "))

print("Closing program...")