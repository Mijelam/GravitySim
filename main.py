import pygame
from input.controller import bodies
from settings import WINDOW_WIDTH, WINDOW_HEIGHT, FPS, BLACK


pygame.init()
window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("Gravity Simulation")
clock = pygame.time.Clock()

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    window.fill(BLACK)
    
    for body in bodies:
        body.update_position(bodies)
        radius = max(5, int(body.mass ** 0.5))  
        pygame.draw.circle(window, body.color, (int(body.position_x), int(body.position_y)), radius)

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
