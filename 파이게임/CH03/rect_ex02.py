import pygame, sys
from pygame.locals import *

# 색상 상수
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

width = 500
height = 500

pygame.init()
screen = pygame.display.set_mode((width, height))

# Rect 객체 생성
r1 = pygame.Rect(width/2-30, height/2-30, 60, 100)
mario1 = pygame.image.load('mario.png')
mario1 = pygame.transform.scale(mario1, (60, 100))
while True:
	for event in pygame.event.get():
		if event.type == QUIT:
			pygame.quit()
			sys.exit()

	# 키보드 이벤트 처리
	keyInput = pygame.key.get_pressed()


	screen.fill(WHITE)
	# 생성한 Rect 객체 그리기

	pygame.display.update()