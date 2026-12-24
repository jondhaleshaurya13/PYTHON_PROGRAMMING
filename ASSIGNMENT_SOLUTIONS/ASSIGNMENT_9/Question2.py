#Write a program which contains one function ChkGreater () that accepts two numbers and prints the greater number.

def ChkGreater(No1,No2):

    if (No1 > No2):
        return No1
    else:
        return No2

def main():

    Value1 = int(input("Enter First Value : "))
    Value2 = int(input("Enter Second Value : "))

    Ans = ChkGreater(Value1,Value2)

    print("Greater Number is : ",Ans)

if __name__=="__main__":
    main() 