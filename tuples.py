tuple = (1,4,5)
print(tuple)


tuple1 = (123,'siddu',23.2)
print(tuple1)

#nested tuple

tuple2 = ('matrix',[1,2],(3,445,5))
print(tuple2)

tuple3 = 123,'siddu',23.2
print(tuple3)


# tuple unpacking
id,name,salary = tuple3
print(id)
print(name)
print(salary)

nest_tuple = ('matrix',[1,2,8],[3,6,5])
print(nest_tuple[2][2])


tupll = ('w','e','l','c','o','m','e')
print(tupll)

#get error..it cant be altered
# tupll[4] = 'x'
# print(tupll)

print(tupll.count('e'))
print(tupll.index('c'))

print('c' in tupll )
print('a' in tupll)

for letters in tupll:
    print('letter is :' ,letters)


tuple5 = (1,3,6,8,7,87)
print(max(tuple5))
print(sorted(tuple5))
print(len(tuple5))