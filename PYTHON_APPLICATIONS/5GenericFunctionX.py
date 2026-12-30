#code 5

def Addition(No1,No2):
    Result = None
    #fact basnar ye mahit ye ,no comapriosn with null
    #datatype 
    Result = No1+No2
    return Result


def main():
    
    Ans = Addition(10,11)
    print(Ans)

    Ans = Addition(10.2,11.5)
    print(Ans)

    Ans = Addition("Jay","Ganesh")
    print(Ans)

if __name__=="__main__":
    main()