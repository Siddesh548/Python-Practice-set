dict = {1:'Hello',2:'Hi',3:'world'}
print(dict)
print(dict[2])

# insertion
dict[4] = 'Namaste'
print(dict)

print(dict.pop(2))

# removes the end value
print(dict.popitem())
print(dict)

# craetign new dict using comprehenssion
squares = {x : x*x for x in range(5)}
print(squares)
print( 2 in squares)


print(len(squares))
print(sorted(squares))