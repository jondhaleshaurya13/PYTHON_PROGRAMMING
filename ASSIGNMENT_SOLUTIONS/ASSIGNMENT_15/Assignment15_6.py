# 6 Write a lambda function using reduce () which accepts a list of numbers and returns the minimum
# element
from functools import reduce

Minimum = lambda No1, No2: No1 if No1 < No2 else No2

def main():

    Data = []

    Size = int(input("Enter number of elements : "))

    for i in range(Size):
        No = int(input("Enter number : "))
        Data.append(No)

    print("Input Data : ", Data)

    RData = reduce(Minimum, Data)

    print("Minimum element is : ", RData)


if __name__ == "__main__":
    main()
