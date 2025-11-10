class student:
    grade=10
    print("holo i am from grade",grade)
s=student
    
class vehicle:
    def __init__(self,speed,mileage):
        self.speed=speed
        self.mileage=mileage
mode=vehicle(420,18)
print("speed is",mode.speed)
print("mileage is",mode.mileage)


class parrot:
    species="bird"
    def __init__(self,name,age):
        self.name=name
        self.age=age
var1=parrot("blu",10)
var2=parrot("woo",15)
print("blu is a {}".format(var1.species))
print("woo is a {}".format(var2.species))
print("{} is {} years old".format(var1.name,var1.age))
print("{} is {} years old".format(var2.name,var2.age))
    
