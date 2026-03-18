print("please enter two numbers that you would like to operate")

a = float(input("please enter number a: "))

b = float(input("please enter number b: "))

addition = a + b
subtraction = a - b
multiplication = a * b
devision = a / b

imput = (input("would you want to add, subtract, multiply or devide a and b?: "))

if imput == "add":
    print(addition)
elif imput == "subtract":
    print(subtraction)
elif imput == "multiply":
    print(multiplication)
elif imput == "devide":
    print(devision)
else:
    print("null")
