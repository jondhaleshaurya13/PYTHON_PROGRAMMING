# Write a program which accepts one number and prints its factors.

def DisplayFactors(No):

    i = 1

    while(i <= No):

        if(No % i == 0):
            print(i, end=" ")

        i = i + 1


def main():

    Value = int(input("Enter the number : "))

    DisplayFactors(Value)


if __name__=="__main__":
    main()