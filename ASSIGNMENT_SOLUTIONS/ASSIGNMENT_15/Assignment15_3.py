#3. Write a lambda function using filter () which accepts a list of numbers and returns a list of odd numbers 

CheckOdd = lambda No: No % 2 != 0

def main():

    Data = []

    Size = int(input("Enter number of elements : "))

    for i in range(Size):
        No = int(input("Enter number : "))
        Data.append(No)

    print("Input Data : ", Data)

    FData = list(filter(CheckOdd, Data))

    print("Odd numbers are : ", FData)


if __name__ == "__main__":
    main()