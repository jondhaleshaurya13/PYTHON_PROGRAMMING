# Write a program which accepts one number and prints sum of digits.
# Input: 123
#Output: 6

def SumOfDigit(No):
    sum = 0 

    while(No>0):
        Remainder = No % 10
        sum = sum + Remainder
        No = No // 10

    return sum    

def main(): 
    
    Value = int(input("Enter the number : "))
    Total =SumOfDigit(Value)
    print("Sum of given digit is : ",Total)


if __name__=="__main__":
    main()
