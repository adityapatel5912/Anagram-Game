result = ""
def check(str1,str2):
    global result
    if (sorted(str1)==sorted(str2)):
        result = "Anagram"
    else:
        result = "Not Anagram"
def anagram():
    str1 = input("Enter the first word:")
    str2 = input("Enter the second word:")
    check(str1,str2)
    print("The words are",result)

if __name__=="__main__":
    anagram()