L=[9,8,3,5,6,7,2,1,10]
print("Original list", L)

count=0

for i in L:
    count +=1

avg=count/len(L)

print("sum=" ,count)
print("avarage=", avg)

L.sort()
print(L)

print("smallest element is", L[0])
print("largest element is", L[-1])

