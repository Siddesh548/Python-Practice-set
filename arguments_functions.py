# function taking arguments and returning a value

def findmax(a, b):
    if a>b:
        return a
    else:
        return b
a = input('enter the num1:')
b = input('enter the num2:')
print('Max number between num1 and numb2 is :' ,findmax(a,b))


# using built-in function key max()
def findmax(a, b):
    return max(a, b)

a = int(input("Enter num1: "))
b = int(input("Enter num2: "))
print("Max number is:", findmax(a, b))



# function with default parameter

def hello(name,msg = 'how are you?'):
    print('Hello' ,name,msg)

hello('Siddu')


# function with arbitary arguments

def sumAll(*args):
    sum = 0
    for i in args:
        sum += i
    return sum
print(sumAll(1,2,3,4,5))