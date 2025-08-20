set1 = {11,24,554,66,77}
print(set1)

set2 = {12,23.4,"apple",(23,45)}
print(set2)

set3 = {1,1,33,44,33,4,4,}
print(set3)

my_set = set([1,2,3,4])
print(my_set)

set3.add(45)
print(set3)

set3.update([23,67])
print(set3)

set3.discard(44)
print(set3)

set3.remove(33)
print(set3)

set3.difference_update({1,4})
print(set3)


set5 = {11,12,13,14,15}
print(set5.pop())

print(set3.clear())
print(set3)

s1 = {0,1,2,3,4,5}
s2 = {4,5,6,7,8,9}

print(s1)
print(s2)


# union operator --> |
print(s1|s2)
print(s1.union(s2))

# intersection operator --> & 
print(s1 & s2)
print(s1.intersection(s2))

# difference operator --> -
print(s1-s2)
print(s1.difference(s2))

# symmetric difference operator --> ^
print(s1^s2)
print(s1.symmetric_difference(s2))


# set membership
print(2 in s1)
print(5 in s2)

#iterating in set
for letter in set("welcome"):
    print(letter)