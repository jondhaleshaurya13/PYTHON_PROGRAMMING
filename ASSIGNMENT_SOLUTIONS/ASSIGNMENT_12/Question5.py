# Write a program which accepts one number and prints that many numbers in reverse order.

def Display(No):

    while(No >= 1):

        print(No, end=" ")

        No = No - 1


def main():

    Value = int(input("Enter the number : "))

    Display(Value)


if __name__=="__main__":
    main()