
num=int(input("Enter a no. "))
p=True
if num<=1:
    p=False
else:
    for i in range(2,num+1):
        for j in range(2,i):
            if i%j==0:
                break
            else:
                if i==num:
                    p=True
                    break
                else:
                    p=False
if p:
 print("Prime")
else:
 print("Not prime")    
                    