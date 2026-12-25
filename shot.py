import pygame
from circleshape import CircleShape
from constants import *

class Shots(CircleShape):

    def __init__(self, x, y):
        super().__init__(x, y, SHOT_RADIUS)

    def draw(self, screen) -> None:
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self: float, dt: float) -> None:
        self.position += (self.velocity * dt) * PLAYER_SHOT_SPEED