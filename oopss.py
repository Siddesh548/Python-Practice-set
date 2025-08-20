class myBird:

    def __init__(self):
        print('myBird class constructor is executing')
    
    def whattype(self):
        print('i am a bird')
    
    def canswim(self):
        print('i can swim')


class Parrot:

    #class attribute
    species = 'bird'
    
    #instance attribute
    def __init__(self,name,age):
        print('myparrot class contructor is executing..')
        self.name = name
        self.age = age
    
    def cassing(self,thissong):
        print('{} can sing', format(self.name,thissong))

# declaring instace of the class
mp1 = Parrot('myparrot',10)

# accessing the class attribute
print('mp1 is a {}'.format(mp1.__class__.species))

# accessing the instance attribute
print('{} is {} years of age'.format(mp1.name,mp1.age))

#### inheritance ####

# class penguin is inheriting from class myBird 

class penguin(myBird):

    def __init__(self):
        super().__init__()
        print('penguin is ready')

    def whoisthis(self):
        print(' i am penguin')

    def canwalk(self):
        print(' i can walk')

# create an object
pg2 = penguin()

# calling method
pg2.whoisthis()
pg2.canwalk()
pg2.canswim()


##### Data Encaplsulation #####

class computer():

    def __init__(self):
        self.maxcomputerprice = 20000

    def mysell(self):
        print('selling price is: {}'.format(self.maxcomputerprice))

    def setmaxcomputerprice(self,price):
        self.maxcomputerprice = price

pc = computer()
pc.mysell()

# change the price
pc.setmaxcomputerprice (40000)
pc.mysell()

# using setter function
pc.setmaxcomputerprice(50000)
pc.mysell()