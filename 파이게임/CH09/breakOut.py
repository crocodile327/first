import pygame, sys
from pygame.locals import *


def gameInit():
    global gameStart
    gameStart = False
    stick.centerx = width / 2
    r1.centerx = stick.centerx
    r1.bottom = stick.top

pygame.init()
width = 800
height = 500
screen = pygame.display.set_mode((width, height))
stick = pygame.Rect(340, 470, 120, 20)
r1 = pygame.Rect(390, 440, 25, 25)


vel = [-3,-3]

brickList = []
x = 20
y = 10

for i in range(5):
    for j in range(9):
        brick = pygame.Rect(x,y,80,30)
        brickList.append(brick)
        x += 85
    x = 20
    y += 35
gameStart = False
gameInit()

while True:
    pygame.time.delay(8)
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()
        if event.type == KEYDOWN and event.key == K_SPACE:
            gameStart = True

    if gameStart:
        keyInput = pygame.key.get_pressed()
        if keyInput[K_LEFT] and stick.left >= 0:
            stick.left -= 5   # 속도 조금 키워도 좋아요
        elif keyInput[K_RIGHT] and stick.right <= width:
            stick.right += 5
        r1.x += vel[0]
        r1.y += vel[1]
        if r1.left <0 or r1.right > width:
            vel[0] *= -1
        if r1.top < 0:
            vel[1]*=-1
        if r1.bottom > height:
            gameInit()


    if r1.colliderect(stick):
        vel[1]*=-1

    for brick in brickList:
        if r1.colliderect(brick):
            brickList.remove(brick)
            vel[1] *= -1


    screen.fill((0, 0,0))
    for brick in brickList:
        pygame.draw.rect(screen,(0,0,255),brick)
    pygame.draw.rect(screen, (255,255,255), stick)
    pygame.draw.rect(screen,(255,0,0),r1)
    pygame.display.update()