#code 4
# This program demonstrates Keyword Arguments and Return Statement in Python.
def Addition(No1,No2):
    Result = None
#None is a special constant in Python that represents the absence of a value. It can be used to 
#initialize a variable when a meaningful value has not yet been assigned    
    #datatype 
    print(No1)
    print(No2)
    Result = No1+No2
    return Result


def main():
    
    Ans = Addition(No2=10,No1=11)
    print(Ans)


if __name__=="__main__":
    main()