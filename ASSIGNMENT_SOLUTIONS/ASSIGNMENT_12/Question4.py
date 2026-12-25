# Write a program which accepts one number and prints that many numbers starting from 1.

def Display(No):

    i = 1

    while(i <= No):

        print(i, end=" ")

        i = i + 1


def main():

    Value = int(input("Enter the number : "))

    Display(Value)


if __name__=="__main__":
    main()