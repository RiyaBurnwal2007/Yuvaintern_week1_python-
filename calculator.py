num1=int(input("Enter first no:"))
num2=int(input("enter second no:"))
operator=input("Enter Operator")
if(operator == "+"):
  print(num1,"+",num2,"=",num1+num2)
elif(operator == "-"):
  print(num1,"-",num2,"=",num1-num2)
elif(operator == "*"):
  print(num1,"*",num2,"=",num1*num2)
elif(operator == "/"):
  if(num2!=0):
    print(num1,"/",num2,"=",num1/num2)
  else:
    print("cannot divide by zero")
else:
  print("invalid operator")