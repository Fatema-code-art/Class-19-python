def macth_words(words):
    a=0
    list=[]
    
    for word in words:
        if len(word)>1 and word[0]==word[-1]:
            a += 1
            list.append(word)

        print("list of words with frist last charecter same \n", list)
        return a
        
count=macth_words(['abc', 'cfc','xyz','aba', '1221' ])
print("number of words having frist last charecter same \n",count)