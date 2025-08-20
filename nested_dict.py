people = {
    1:{'name':'siddu','age':22},
    2:{'name':'tushar','age':23}
}
print(people)
print(people[1]['age'])


# adding elements

people[3] = {}

people[3]['name'] = 'tejas'
people[3]['age'] = 24
people[3]['status'] = 'single'

print(people)

people[4] = {'name':'ram','age':21,'status' :'single'}
print(people)

# deleting #

del people[3]['status']
print(people)

del people[3],people[4]
print(people)


# iterating through a nested dict #

print(people.items())

for p_id,p_info in people.items():
    print('\n Person ID:',p_id)

    for key in p_info:
       #print('\n name :',p_info)
        print(key + ':',p_info[key])