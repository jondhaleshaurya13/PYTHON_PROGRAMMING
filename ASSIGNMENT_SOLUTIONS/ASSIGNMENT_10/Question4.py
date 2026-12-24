# Write a program which accepts one number and prints all even numbers till that number.
#Input: 10
#Output: 2 4 6 8 10

def EvenNumber(No):

    for i in range(1,No+1):

        if(i%2==0):

            print(i,end=" ")

def main():

    Value =int(input("Enter the number : "))

    EvenNumber(Value)

if __name__=="__main__":
    main()