#7. Write a lambda function which accepts one number and returns True if divisible by 5
CheckOdd = lambda No: No % 2 != 0

Check = lambda No: No % 5 == 0

def main():
    Value = int(input("Enter a number: "))

    Result = Check(Value)

    if Result == True:
        print("Number is divisible by 5")
    else:
        print("Number is not divisible by 5")

if __name__ == "__main__":
    main()