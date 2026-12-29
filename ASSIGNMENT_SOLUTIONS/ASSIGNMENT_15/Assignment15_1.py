#1. Write a lambda function using map () 
# which accepts a list of numbers and returns a list of squares of each number 

Square = lambda No: No * No

def main():

    Data = []

    Size = int(input("Enter number of elements : "))

    for i in range(Size):
        No = int(input("Enter number : "))
        Data.append(No)

    print("Input Data : ", Data)

    FData = list(filter(Square, Data))

    MData = list(map(Square, FData))

    print("Squares of all elements : ", MData)


if __name__ == "__main__":
    main()