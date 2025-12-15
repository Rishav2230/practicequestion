a=int(input("Enter a no."))
b=int(input("Enter a no."))
c=int(input("Enter a no."))

if a==b and b==c:
    print("All THE NUMBERS ARE EQUAL")
elif a>b and a>c:  
    print(f"{a} is greatest no.")  
elif a<b and b>c:  
    print(f"{b} is greatest no.")      
elif a<c and b<c:  
    print(f"{c} is greatest no.")      
else:
    print("NOT A NUMBER")    