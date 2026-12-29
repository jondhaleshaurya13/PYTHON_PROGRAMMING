#9. Write a lambda function using reduce () which accepts a list of numbers and returns the product 
# of all elements
from functools import reduce

Multiplication = lambda No1, No2: No1 * No2

def main():

    Data = []

    Size = int(input("Enter number of elements : "))

    for i in range(Size):
        No = int(input("Enter number : "))
        Data.append(No)

    print("Input Data : ", Data)

    RData = reduce(Multiplication, Data)

    print("Product of all elements : ", RData)


if __name__ == "__main__":
    main()