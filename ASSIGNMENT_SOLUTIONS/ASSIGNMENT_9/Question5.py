#Write a program which accepts one number and checks whether it is divisible by 3 and 5

def Divisible(No):

    if(No % 3 == 0)and(No % 5 == 0):
        return True
    else:
        return False
    
def main():

    Value = int(input("Enter the number : "))

    ans = Divisible(Value)

    if(ans == True):
        print("Given number divisible by 3 and 5")
    else:
        print("Given number is not divisible by 3 and 5")  

if __name__=="__main__":
    main()