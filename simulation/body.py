from settings import G, TIME_STEP
import math

""""
This class represents a celestial body in the simulation.
""" 
class  Body:
    def __init__(self, mass, position_x, position_y,color):
        self.mass = mass     # Mass of the body
        self.position_x = position_x  # X coordinate
        self.position_y = position_y  # Y coordinate
        self.velocity_x = 0  # Velocity in X direction
        self.velocity_y = 0  # Velocity in Y direction
        self.acceleration_x = 0  # Acceleration in X direction
        self.acceleration_y = 0  # Acceleration in Y direction
        self.color = color

    def update_position(self, bodies): #bodies represents all other bodies in the simulation
        
        """"
        We have to reset the acceleration in order to prevent accumulation from previous calculations
        which would lead to super high speed movements
        """
        self.acceleration_x = 0
        self.acceleration_y = 0

        for  me  in  bodies:
            if me is self:
                continue #Because we ddon't want to calculate the gravitational force on itself
                         #That would lead to division by zero cuz the distance would be zero
                         #F=G(m1*m2)/r^2

            #The next step is to calculate the distance between the two bodies
            #Using the euclidean distance formula
            dx,dy = me.position_x - self.position_x, me.position_y - self.position_y
            distance_squared = dx**2 + dy**2
            distance = math.sqrt(distance_squared)
            
            F = G * (self.mass * me.mass) / distance_squared
            
            # F * dx/distance  force in X direction
            # F * dy/distance  force in Y direction
            # Dividing by self.mass converts force into acceleration (a = F/m)
            self.acceleration_x += F * dx / (distance * self.mass)
            self.acceleration_y += F * dy / (distance * self.mass)

        # The next step is to  update the velocity and position using the calculated acceleration
        self.velocity_x += self.acceleration_x * TIME_STEP
        self.velocity_y += self.acceleration_y * TIME_STEP

        self.position_x += self.velocity_x * TIME_STEP
        self.position_y += self.velocity_y * TIME_STEP
