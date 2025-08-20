class myBird:
    def __init__(self):
        print("class is excecting")
    
    def whatType(self):
        print('I am a bird')

    
class myPengiun(myBird):
    def __init__(self):
        super().__init__()
        print('my penguin class is executing..')

    def whoisThis(self):
        print('I am penguin')

pg1 = myPengiun()
print(pg1.whatType())
pg1.whoisThis()
