class Vehicle:
    def __init__(self, max_speed, mileage):

        self.max_speed = max_speed
        self.mileage = mileage
    def Anushka(self):
        print("This is created by Anushka")

    
modelX = Vehicle(240, 18)

print("Model max speed:" , modelX.max_speed)
print("Model mileage:" , modelX.mileage)

modelY = Vehicle(234567, 23)

print("Model max speed:" , modelY.max_speed)
print("Model mileage:" , modelY.mileage)

modelZ = Vehicle(199, 29384756)

print("Model max speed:" , modelZ.max_speed)
print("Model mileage:" , modelZ.mileage)

modelX.Anushka()