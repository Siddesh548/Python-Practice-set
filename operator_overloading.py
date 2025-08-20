class mypoint():

    def __init__(self, x = 0, y = 0):
        self.x = x
        self.y = y

    def __str__(self):
        return '({0},{1})'.format(self.x,self.y)
    
    def __add__(self,other):
        x = self.x + other.x 
        y = self.y + other.y
        return mypoint(x,y)
    
p1 = mypoint(1,2)
p2 = mypoint(4,6)
print(p1)
print(p2)
print(p1 + p2)
print(p1.__add__(p2))



##### indentation ####

for i in range(1,4):
    for j in range(1,5):
        print(i,j)

        
    