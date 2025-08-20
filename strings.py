str = 'Welcome'
print(str)

str1 = ''' hello world!
welcome'''
print(str1)

print(str[2])
print(str[1:-1])

str3 = 'welcome'
str4 = 'to all'
print(str3+str4)

str_enumarate = list(enumerate(str))
print(str_enumarate)

# iterating through a string
letter_count = 0
for letters in str:
    if (letters == 'e'):
        letter_count += 1
print(letter_count)


# format method

default_order = "{} {} {}".format('Today','is','Friday')
print(default_order)

print("{0} is {0:b}".format(10))

print(str.find('m'))