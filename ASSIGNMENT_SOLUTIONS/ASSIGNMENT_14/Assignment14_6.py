#6.Write a lambda function which accepts one number and returns True if number is odd otherwise False
CheckOdd = lambda No: No % 2 != 0

def main():
    Value = int(input("Enter a number: "))

    Result = CheckOdd(Value)

    if Result == True:
        print("Number is Odd")
    else:
        print("Number is Even")

if __name__ == "__main__":
    main()