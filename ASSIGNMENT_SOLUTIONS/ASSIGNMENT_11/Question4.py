# Write a program which accepts one number and prints reverse of that number.
#Input: 123
#Output: 321

def RevNumber(No):

    Rev = 0
    while(No!= 0):

        Digit = No%10
        Rev = Rev *10+Digit
        No = No // 10

    return Rev

def main():

    Value = int(input("Enter the number : "))

    Reverse = RevNumber(Value)
    print("Reverse number of given number is : ",Reverse)

 
if __name__=="__main__":
    main()    