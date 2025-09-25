#calculations using match case
a = int(input("Give the value of a:"))
b = int(input("Give the value of b:"))
operator = input("Select the operator:")
match operator:
    case "+":
        print(a+b)
    case "-":
        print(a-b)
    case "*":
        print(a*b)
    case "/":
        print(a/b)
    case _:
        print("Wrong input")
print("Thank you!")