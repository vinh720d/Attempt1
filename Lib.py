import pygame

class Car:
	speed = 4
	size = 50
	color = (255, 0, 0)
	def __init__(self, x, y):
		self.x = x
		self.y = y

	def move_up(self):
		self.y -= self.speed

	def move_down(self):
		self.y += self.speed

	def move_right(self):
		self.x += self.speed

	def move_left(self):
		self.x -= self.speed

	def render(self, screen):
		pygame.draw.rect(screen, self.color, (self.x, self.y, self.size, self.size))

