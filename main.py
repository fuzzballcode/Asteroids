import pygame
import sys
from shot import *
from asteroid import Asteroid 
from asteroidfield import AsteroidField
from constants import SCREEN_WIDTH
from constants import SCREEN_HEIGHT
from logger import log_state, log_event
from player import Player
x = SCREEN_WIDTH / 2
y = SCREEN_HEIGHT / 2
def main():

	pygame.init()
	clock = pygame.time.Clock()
	dt = 0.0
	screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
	print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
	print(f"Screen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}")
	updatable = pygame.sprite.Group()
	drawable = pygame.sprite.Group()
	Player.containers = (updatable, drawable)
	
	asteroids = pygame.sprite.Group()
	Asteroid.containers = (asteroids, updatable, drawable)
	AsteroidField.containers = updatable
	asteroid_field = AsteroidField()
	player = Player(x,y)

	shots = pygame.sprite.Group()
	Shot.containers = (shots, drawable, updatable)



	Truth = True
	while Truth == True:
		log_state()
		for event in pygame.event.get():
			if event.type == pygame.QUIT:
				return
		screen.fill("black")
		dt = clock.tick(60) / 1000
		updatable.update(dt)

		for asteroid in asteroids:
			if asteroid.collides_with(player) == True:
				log_event("player_hit")
				print("Game over!")
				sys.exit()

			for shot in shots:
				if asteroid.collides_with(shot) == True:
					log_event("asteroid_shot")
					asteroid.split()
					shot.kill()


		for drawn in drawable:
			drawn.draw(screen)

		pygame.display.flip()

if __name__ == "__main__":
	main()


