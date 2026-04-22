#Simple Calculator
n = int(input("Enter the 1 number:"))
j = (input("Enter the opertor:"))
m = int(input("Enter the 2 number:"))
if(j=="+"):
    sum = n+m
    print(sum)
elif(j =="*"):
    mul = n*m
    print(mul)
elif(j=="/"):
    div = n/m 
    print(div)
elif(j=="-"):
    sub = n-m
    print(sub)   