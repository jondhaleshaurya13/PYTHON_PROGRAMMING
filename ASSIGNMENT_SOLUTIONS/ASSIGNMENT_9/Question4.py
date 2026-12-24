# Write a program which accepts one number and prints cube of that number.

def Cube(No):

    Result = No*No*No
    return Result

def main():

    Value = int(input("Enter the number : "))
    ans = Cube(Value)
    print("Cube of given number is : ",ans)


if __name__=="__main__":
    main()