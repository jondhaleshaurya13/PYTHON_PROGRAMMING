# Write a program which accepts one character and checks whether it is vowel or consonant.

def ChkVowel(Char):

    if(Char == 'a' or Char == 'e' or Char == 'i' or Char == 'o' or Char == 'u' or
       Char == 'A' or Char == 'E' or Char == 'I' or Char == 'O' or Char == 'U'):
        return True
    else:
        return False


def main():

    Value = input("Enter the character : ")

    YesNo = ChkVowel(Value)

    if(YesNo == True):
        print("Given character is Vowel")
    else:
        print("Given character is Consonant")


if __name__ == "__main__":
    main()