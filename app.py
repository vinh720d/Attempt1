

class Car:
	speed = 4
	size = 50
	color = (0, 255, 0)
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


WIDTH, HEIGHT = 500, 500



import pygame

pygame.init()

screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.RESIZABLE)

car = Car(WIDTH, HEIGHT)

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