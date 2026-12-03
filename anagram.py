def is_anagram(s1,s2):
    s1=s1.replace(" ","")
    s2=s2.replace(" ","")
    
    if sorted(s1.lower())==sorted(s2.lower()):
        return True
    return False
s1=input("Enter 1st string: ")
s2=input("Enter 2nd string: ")
print(is_anagram(s1,s2))

