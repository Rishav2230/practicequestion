number=int(input("Enter a no:"))
a=0
b=1
print(a)
print(b)
for i in range(2, number + 1):
    c=a+b
    a=b
    b=c
    print(c)
