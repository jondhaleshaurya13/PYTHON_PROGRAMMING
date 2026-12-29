# 8. Write a lambda function using filter () which accepts a list of numbers and returns a list of numbers divisible by
#  both 3 and 5

Check = lambda No: No % 3 == 0 and No % 5 == 0

def main():

    Data = []

    Size = int(input("Enter number of elements : "))

    for i in range(Size):
        No = int(input("Enter number : "))
        Data.append(No)

    print("Input Data : ", Data)

    FData = list(filter(Check, Data))

    print("Numbers divisible by both 3 and 5 : ", FData)


if __name__ == "__main__":
    main()