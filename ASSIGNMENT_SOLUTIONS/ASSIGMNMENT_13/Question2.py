# Write a program which accepts radius of circle and prints area of circle.

def Area(Radius):

    PI = 3.14

    Ans = PI * Radius * Radius

    return Ans


def main():

    Value = int(input("Enter the radius : "))

    Ret = Area(Value)

    print("Area of circle is :", Ret)


if __name__=="__main__":
    main()