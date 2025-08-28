num1=input("Enter first number: ")
num2=input("Enter second number: ")
op=input("Enter operation (+, -, *, /): ")
if op == '+':
    print(float(num1) + float(num2))
elif op == '-':
    print(float(num1) - float(num2))
elif op == '*':
    print(float(num1) * float(num2))
elif op == '/':
    if float(num2) == 0:
        print("Error: Division by zero")
    else:
        print(float(num1) / float(num2))
else:
    print("Invalid operation")