import pygame
import random
from logger import *
from circleshape import *
from constants import *

class Asteroid(CircleShape):

    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)
        self.position: pygame.Vector2 = pygame.Vector2(x, y)
        self.radius = radius
    
    def draw(self, screen) -> None:
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt: float) -> None:
        self.position += self.velocity * dt

    def spawn(
        self, radius: float, position: pygame.Vector2, velocity: pygame.Vector2
    ) -> None:
        asteroid = Asteroid(position.x, position.y, radius)
        asteroid.velocity = velocity

    def split(self) -> None:
        self.kill()
        if self.radius == ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        new_angle = random.uniform(20, 50)
        asteroid_one_velocity = pygame.math.Vector2.rotate(self.velocity, new_angle)*1.2
        asteroid_two_velocity = pygame.math.Vector2.rotate(self.velocity, -1*new_angle)*1.2
        new_asteroid_radius = self.radius - ASTEROID_MIN_RADIUS
        self.spawn(new_asteroid_radius, self.position, asteroid_one_velocity)
        self.spawn(new_asteroid_radius, self.position, asteroid_two_velocity)