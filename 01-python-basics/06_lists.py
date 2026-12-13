#alicing and indexing
# marks=[2,5,4,7,"abc"]
# print(marks[:5])
# print(marks[-2,-5])

#Method...
# m=[1,5,4,6,7]
# m.append(5)
# m.insert(3,20)
# m.sort(reverse=True)#for decreasing
# m.reverse()

#loops in lists
m=[3,4,3,10]
idx=0
value=10
for val in m:
    if value==val:
        print(f"{value} found at {idx}")
    idx=idx+1
