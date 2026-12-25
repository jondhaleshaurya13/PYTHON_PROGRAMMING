# Write a program which accepts one number and checks whether it is perfect number or not.

def PerfectNumber(No):

    Sum = 0
    i = 1

    while(i < No):

        if(No % i == 0):
            Sum = Sum + i

        i = i + 1

    if(Sum == No):
        return True
    else:
        return False


def main():

    Value = int(input("Enter the number : "))

    Ret = PerfectNumber(Value)

    if(Ret == True):
        print("Given number is perfect number")
    else:
        print("Given number is not perfect number")


if __name__=="__main__":
    main()