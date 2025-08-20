try:
    a = 'siddu'
    b = int(a)
    print('b = ',b)
except:
    print('exception raised..')


try:
    a = 2/0
    print('a is',a)
    #c = a/b
except ZeroDivisionError:
    print('divided by zero is not possible')


# try...finally
try:
    print('in try block')
    raise TypeError
except:
    print('in except block')
finally:
    print('in the finally block')