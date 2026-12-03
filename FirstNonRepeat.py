def FirstNonRepeat(s):
   count={}
   for  i in s:
      count[i]=count.get(i,0)+1
   for i in s:
      if count[i]==1:
         return i
   return None
s=input("Enter a string: ")
print(FirstNonRepeat(s))