#Write a program which accepts one number and checks whether it is palindrome or not.
#Input: 121
#Output: Palindrome

def PlindromeNumber(No):

    Preserve = No
    Rev = 0
    while(No!= 0):

        Digit = No%10
        Rev = Rev *10+Digit
        No = No // 10

    if(Preserve == Rev):
        return True
    else:
        return False

def main():

    Value = int(input("Enter the number : "))

    YesNo = PlindromeNumber(Value)

    if(YesNo == True):
        print("Given no is palindrome number ")
    else:
        print("Given no is't palindrome number ")   
    
if __name__=="__main__":
    main()    