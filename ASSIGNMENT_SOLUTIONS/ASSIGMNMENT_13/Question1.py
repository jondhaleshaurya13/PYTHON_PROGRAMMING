# Write a program which accepts length and width of rectangle and prints area.

def Area(Lenght, Width):

    Ans = Lenght * Width

    return Ans


def main():

    Value1 = int(input("Enter the length : "))
    Value2 = int(input("Enter the width : "))

    Ret = Area(Value1, Value2)

    print("Area of rectangle is :", Ret)


if __name__=="__main__":
    main()