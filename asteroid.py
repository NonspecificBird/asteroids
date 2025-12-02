from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS, ASTEROID_MAX_RADIUS
from logger import log_event
import random
import pygame
# end imports

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    # draw override
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)


    # update override
    def update(self, dt):
        self.position += self.velocity * dt

    # kill asteroid then spawn two more if original was not the minimum size
    def split(self):
        # kill off asteroid
        self.kill()
        
        # if asteroid is small then end, else split 
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            
            # generate random angle between 20 and 50 for new asteroids
            rand_angle = random.uniform(20, 50)
            
            # sets vector for new asteroids with a1 angle being pos and a2 angle being neg
            a1_vec = pygame.math.Vector2.rotate(self.velocity, rand_angle)
            a2_vec = pygame.math.Vector2.rotate(self.velocity, -rand_angle)

            new_radius = self.radius - ASTEROID_MIN_RADIUS
            
            # sets the postion of the new asteroids and their new radius
            asteroid_1 = Asteroid(self.position[0], self.position[1], new_radius)
            asteroid_2 = Asteroid(self.position[0], self.position[1], new_radius)
            
            # sets velocity for new asteroids
            asteroid_1.velocity = a1_vec * 1.2
            asteroid_2.velocity = a2_vec * 1.2