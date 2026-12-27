print("Enter First Number :  ")
No1 = input() 
#he most important concept here is input() always returns a string (str), 
#even when the user enters a number.
#Suppose you enter 10.
#Python stores "10" as a string, not integer 10.

print(type(No1))
print("Enter Second Number :  ")
No2 = input()

Ans = No1 + No2
#Here, Python performs string concatenation (joining),
#not mathematical addition.
print("Addition is : ",Ans)
