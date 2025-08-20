print(5 == 5)

print(None == 0)
print(None == False)
print(None == True)
print(None == None)


def void_func():
    a = 1
    b = 2
    c = a + b
x = void_func()
print(x)


import math as myMath
print(myMath.cos(myMath.pi))


for i in range(1,11):
    if i == 7:
        break
    print(i)

for i in range(1,11):
    if i == 7:
        continue
    print(i)
    

class Exampleclass:
    def func1(parameters):
        print('function1')
    def func2(parameters):
        print('function2')

ob1 = Exampleclass()
print(ob1.func1())


try:
    x = 9
    raise ZeroDivisionError
except ZeroDivisionError:
    print('Division cannot be performed')
finally:
    print("Excecuted successfully")


a = [1,2,3,4,5,6,7]
print( 4 in a)
print(5 not in a)