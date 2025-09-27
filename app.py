import pygame
from Lib import *

pygame.init()

screen = pygame.display.set_mode((500, 500), pygame.RESIZABLE)



running = True

while running:
	screen.fill((255, 255, 255))
	for event in pygame.event.get():
		if event.type == pygame.QUIT:
			running = False
	pygame.display.flip()
pygame.quit()