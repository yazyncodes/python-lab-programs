def add(a,b):
	return a+b
def sub(a,b):
	return a-b
def mul(a,b):
	return a*b
def div(a,b):
	return a/b

print("1.Addition")
print("2.Subtraction")
print("3.Multiplication")
print("4.Division")

choice=int(input("Enter your choice: "))
a=float(input("Enter the first number: "))
b=float(input("Enter the second number: "))

if choice==1:
    print("Result= ",add(a,b))

elif choice==2:
    print("Result=",sub(a,b))
elif choice==3:
    print("Result=",mul(a,b))
elif choice==4:
   if b!=0:
     print("Result=",div(a,b))
   else:
    print("Cannot be divided ")
else:
    print("invalid choice")
