# Gravity Simulation with Pygame

This project is an  experiment to simulate gravitational attraction between celestial bodies using the **Pygame** library in Python. The main goal was to learn and practice physics concepts and Pygame's  capabilities.

![Simulation Demo](videos/1018.gif)

## Description

The simulation models an N-body system where each body attracts the others according to Newton's Law of Universal Gravitation. The implementation calculates the forces, accelerations, and velocities at each time step to update the position of the bodies.

## Technologies Used

*   **Python**
*   **Pygame**


## Core Logic

The heart of the simulation is in `simulation/body.py`, where the `Body` class manages all the physics calculations for each body in the system. The implementation follows these steps:

1.  Calculates the distance between the current body and the others.
2.  Applies the formula `F = G * (m1 * m2) / r²` to get the magnitude of the force.
3.  Splits the force into its horizontal and vertical directions.
4.  Calculates acceleration using `a = F/m`.
5.  Finally, it updates the body's velocity and position.