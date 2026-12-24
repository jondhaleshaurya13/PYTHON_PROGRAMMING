# Write a program which accepts one number and prints square of that number.

def Square(No):

    Result = 0
    Result = No*No
    return Result


def main():

    Value = int(input("Enter a number : "))

    ans = Square(Value)

    print("Square of given number is : ",ans )

if __name__=="__main__":
    main()