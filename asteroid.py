import pygame
from logger import log_event
import random
from circleshape import CircleShape
from constants import *


class Asteroid(CircleShape):

	def __init__(self, x: float, y: float, radius: float) -> None:
    		super().__init__(x, y, radius)


	def draw(self, screen: pygame.Surface):
		pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

	def update(self, dt: float) -> None:
		self.position += (self.velocity * dt)

	def split(self):
		self.kill()
		if self.radius <= ASTEROID_MIN_RADIUS:
			return
		else:
			log_event("asteroid_split")
			angle = random.uniform(20, 50)
			split_1 = self.velocity.rotate(angle)
			split_2 = self.velocity.rotate(-angle)
			new_radius = self.radius - ASTEROID_MIN_RADIUS
			split1 = Asteroid(self.position.x, self.position.y, new_radius)
			split2 = Asteroid(self.position.x, self.position.y, new_radius)
			split1.velocity = split_1 * 1.2
			split2.velocity = split_2 * 1.2
		
