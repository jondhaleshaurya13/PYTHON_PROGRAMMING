#10. Write a lambda function using filter () which accepts a list of numbers and returns the 
# count of even number 
CheckEven = lambda No: No % 2 == 0

def main():

    Data = []

    Size = int(input("Enter number of elements : "))

    for i in range(Size):
        No = int(input("Enter number : "))
        Data.append(No)

    print("Input Data : ", Data)

    FData = list(filter(CheckEven, Data))

    Count = len(FData)

    print("Even numbers are : ", FData)
    print("Count of even numbers : ", Count)


if __name__ == "__main__":
    main()