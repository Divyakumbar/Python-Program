s=input("Enter a string: ")
def rev_string(s):
   chars=list(s)
   rev=[]
   while chars:
    rev.append(chars.pop())
   return "".join(rev)

    
print("The reversed string is:",rev_string(s))
