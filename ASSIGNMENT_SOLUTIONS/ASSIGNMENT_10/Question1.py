#Write a program which accepts one number and prints multiplication table of that number.
#Input: 4
#Output:
#4 8 12 16 20 24 28 32 36 40

def DispalyMulTable(No):

    count = 1
    while count <= 10:

        Table = No * count
        print(Table,end=" ")
        count += 1 


def main():
    Value = int(input("Enter the number : "))
    DispalyMulTable(Value)


if __name__=="__main__":
    main()