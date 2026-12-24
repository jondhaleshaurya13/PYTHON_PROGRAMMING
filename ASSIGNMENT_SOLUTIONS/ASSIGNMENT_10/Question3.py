#Write a program which accepts one number and prints factorial of that number.

def Factorial(No):

    Answer = 1

    for i in range(No,0,-1):

        Answer = Answer * i

    return Answer
    
def main():

    Value = int(input("Enter the number : "))

    Fact = Factorial(Value)

    print("Factorial of given number is : ",Fact)

if __name__=="__main__":
    main()