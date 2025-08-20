a  = 5
print(a)
print(isinstance(a, int))

b = 3+4j
print(isinstance(b,float))
print(isinstance(b,complex))

print(int(19.47))

print(float(10+73))

from fractions import Fraction as F
print(F(1,6))
print(F(2.5))

import random
print('Random number is' ,random.randrange(4,56))

days = ['sun','mon','tue','thu','fri','sat','sun']
print(random.choice(days))


 