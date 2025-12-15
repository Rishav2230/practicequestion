sum=0
num=int(input('Enter a no:'))
rem=0

while num>0:
    rem=num%10
    sum=sum+rem
    num=num//10
print("Sum of Digit:",sum)