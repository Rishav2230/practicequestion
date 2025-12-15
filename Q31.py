num=int(input("Enter a no:"))
if num<=1:
    print("Is not a prime no.")
else:
    p=True
    for i in range(2,num//2+1):
        if num%i==0:     
            p=False    
            break
    if p:
        print(num,"Is prime no.")     
    else:
        print(num,"Is not prime no.")            