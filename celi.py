print("##############")
print("^^^^^^^^^inheritance^^^^^^^^^^^^^^")
class Animal:
    def sensing(self):
        print("All animals can sense")
         
class Donkey(Animal):
    def sensing(self):
        print("The donkey will sense by using skin")
        
A =Animal()
A.sensing()

e =Donkey()
e.sensing()

