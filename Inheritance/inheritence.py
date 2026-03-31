class vehicle():
    def __init__(self, name, maxspeed, milage):
        self.name = name
        self.maxspeed = maxspeed
        self.milage = milage
    
class bus(vehicle):
    pass

school_bus = bus("school volvo",180,12)

print("Name:",school_bus.name,"Speed:",school_bus.maxspeed,"Milage:",school_bus.milage)
