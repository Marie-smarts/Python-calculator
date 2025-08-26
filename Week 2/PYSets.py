# creating an empty set
A = set()
A.add(1)
A.add(3)
A.add(5)

B= {0,2,4,3}
print('Total elements:', len(B))
for stuff in B:
    print(stuff)

    #performing union operations
    print('Union using |:', A | B)
    print('Union using union():', A.union(B))

#Set intersection
print('Intersection using & :', A & B)
print("Intersection using intersection()", A.intersection(B))

#Set differences
print('Differences using - :', A - B)
print("Difference using difference():" , A.difference(B))

# Checking if sets are equal
if A == B:
    print('These sets are equal')
else:
    print('These sets are not equal')    