def frequency_of_words(s):
    l=s.split()
    d={}
    count=1
    for words in l:
        if words  in d:
            d[words]=count+1
        else:
          d[words]=1

    return d
s="The house is The very  is house beatiful"
print(frequency_of_words(s))