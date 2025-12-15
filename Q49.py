str=input("Enter your sentence:")
for i in str:
    if i not in "aeiouAEIOU":
        print(i,end="")