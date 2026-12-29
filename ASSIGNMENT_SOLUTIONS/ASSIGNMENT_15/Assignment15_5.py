#5. Write a lambda function using reduce () which accepts a list of numbers and r
# returns the maximum element.

from functools import reduce

Maximum = lambda No1, No2: No1 if No1 > No2 else No2

def main():

    Data = []

    Size = int(input("Enter number of elements : "))

    for i in range(Size):
        No = int(input("Enter number : "))
        Data.append(No)

    print("Input Data : ", Data)

    RData = reduce(Maximum, Data)

    print("Maximum element is : ", RData)


if __name__ == "__main__":
    main()