# Write a program which accepts one number and prints binary equivalent.

def Binary(No):

    Bin = 0
    i = 1

    while(No != 0):

        Digit = No % 2
        Bin = Bin + Digit * i
        No = No // 2
        i = i * 10

    return Bin


def main():

    Value = int(input("Enter the number : "))

    Ret = Binary(Value)

    print("Binary equivalent is :", Ret)


if __name__=="__main__":
    main()