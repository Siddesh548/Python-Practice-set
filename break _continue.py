# break #

import random as r
rand_num = r.randrange(1,19)
print('number to be guessed :',rand_num)

i = 1
while True:
    print('Number guessed is',i)
    if (i == rand_num):
        print('random num has been guessed')
        break
    i += 1


# continue #

for i in range(1,10):
    if (i % 2 != 0):
        continue
    print(i)