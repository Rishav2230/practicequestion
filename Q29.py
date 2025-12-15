char=input("Enter your sentence :")
vowel='aeiouAEIOU'
vowelcount=0
consonantcount=0
for i in char:
    if ('a'<=i <='z') or ('A'<=i <='Z'):

       if i in vowel:
        vowelcount+=1   
       else:
        consonantcount+=1    
print("Total vowel in sentence is  ",vowelcount)   
print("Total vowel in sentence is  ",consonantcount)     
       