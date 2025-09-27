import pygame
from Lib import *

pygame.init()

screen = pygame.display.set_mode((500, 500), pygame.RESIZABLE)

car = Car(0, 0)

up, down, right, left = False, False, False, False

def update():
	if up:
		car.move_up()
	elif down:
		car.move_down()
	if right:
		car.move_right()
	elif left:
		car.move_left()

def draw():
	car.render(screen)

running = True

FPS = 60
clock = pygame.time.Clock()

while running:
	screen.fill((255, 255, 255))

	update()

	draw()

	for event in pygame.event.get():
		if event.type == pygame.KEYDOWN:
			if event.key == pygame.K_UP:
				up = True
			elif event.key == pygame.K_DOWN:
				down = True
			if event.key == pygame.K_RIGHT:
				right = True
			elif event.key == pygame.K_LEFT:
				left = True
		if event.type == pygame.KEYUP:
			if event.key == pygame.K_UP:
				up = False
			elif event.key == pygame.K_DOWN:
				down = False
			if event.key == pygame.K_RIGHT:
				right = False
			elif event.key == pygame.K_LEFT:
				left = False
		if event.type == pygame.QUIT:
			running = False
	pygame.display.flip()
	clock.tick(FPS)
pygame.quit()