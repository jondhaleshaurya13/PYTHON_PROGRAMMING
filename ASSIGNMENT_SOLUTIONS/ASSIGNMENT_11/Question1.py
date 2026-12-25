#Write a program which accepts one number and checks whether it is prime or not.
#Input: 11
#Output: Prime Number

def ChkPrime(No):

    if No <= 1:
        return False
    
    for i in range(2,No):

        if(No%i==0):
            return False

    return True  


def main():

    Value = int(input("Enter the number : "))
    Ret=ChkPrime(Value)

    if(Ret == True):
        print("Given number is prime ")
    else:
        print("Given number is not prime ")    


if __name__=="__main__":
    main()