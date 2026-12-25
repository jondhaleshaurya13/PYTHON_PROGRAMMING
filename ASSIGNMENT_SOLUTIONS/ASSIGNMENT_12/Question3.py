# Write a program which accepts two numbers and prints addition, subtraction, multiplication and division.

def Addition(No1, No2):
    return No1 + No2

def Subtraction(No1, No2):
    return No1 - No2

def Multiplication(No1, No2):
    return No1 * No2

def Division(No1, No2):
    return No1 / No2


def main():

    Value1 = int(input("Enter first number : "))
    Value2 = int(input("Enter second number : "))

    Ans = Addition(Value1, Value2)
    print("Addition is :", Ans)

    Ans = Subtraction(Value1, Value2)
    print("Subtraction is :", Ans)

    Ans = Multiplication(Value1, Value2)
    print("Multiplication is :", Ans)

    if(Value2 != 0):
        Ans = Division(Value1, Value2)
        print("Division is :", Ans)
    else:
        print("Division is not possible")


if __name__=="__main__":
    main()