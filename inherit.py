class car:
    color="black"
    @staticmethod 
    def start():
      print("car started")
    
    @staticmethod
    def stop():
       print("car are stoped!")
    
class Toyotacar(car):
   def __init__(self,  name):
      self.name = name

car1 = Toyotacar("fortuner")
car2 = Toyotacar("prius")

print(car1.start())
print(car2.stop())
print(car1.color)


