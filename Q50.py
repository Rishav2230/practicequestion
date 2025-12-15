a=int(input("Enter a no:"))
b=int(input("Enter a no:"))
c=int(input("Enter a no:"))
second_largest=0

if a==b and b==c:
    print("All THE NUMBERS ARE EQUAL")
elif (a>b and a<c) or (a>c and a<b):  
    second_largest=a 
elif a>b and b<c or b>c and b<a:
    second_largest=b 
else: 
    second_largest=c 
print(f"second largest number {second_largest}")    