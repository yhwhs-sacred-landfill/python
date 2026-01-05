#!/usr/bin/python2
import pygame, sys, random
from pygame.locals import *

class Bouncer:
    def __init__(self):
        self.rect = pygame.Rect(300, 100, 50, 50)
        self.dir = UPLEFT

    def move(self):
        if self.dir == DOWNLEFT:
            self.rect.left  -= MOVESPEED
            self.rect.top   += MOVESPEED
        if self.dir == DOWNRIGHT:
            self.rect.left  += MOVESPEED
            self.rect.top   += MOVESPEED
        if self.dir == UPLEFT:
            self.rect.left  -= MOVESPEED
            self.rect.top   -= MOVESPEED
        if self.dir == UPRIGHT:
            self.rect.left  += MOVESPEED
            self.rect.top   -= MOVESPEED

    def reposition_if_barrier_hit(self):
        if self.rect.top < 0:
            # self has moved past the top
            if  self.dir == UPLEFT:
                self.dir =  DOWNLEFT
            if  self.dir == UPRIGHT:
                self.dir =  DOWNRIGHT
        if self.rect.bottom > WINHEIGHT:
            # self has moved past the bottom
            if  self.dir == DOWNLEFT:
                self.dir =  UPLEFT
            if  self.dir == DOWNRIGHT:
                self.dir =  UPRIGHT
        if self.rect.left < 0:
            # self has moved past the left side
            if  self.dir == DOWNLEFT:
                self.dir =  DOWNRIGHT
            if  self.dir == UPLEFT:
                self.dir =  UPRIGHT
        if self.rect.right > WINWIDTH:
            # self has moved past the right side
            if  self.dir == DOWNRIGHT:
                self.dir =  DOWNLEFT
            if  self.dir == UPRIGHT:
                self.dir =  UPLEFT

class Food:
    def __init__(self, FOODSIZE, WINWIDTH, WINHEIGHT):
        self.x = random.randint(0, WINWIDTH  - FOODSIZE)
        self.y = random.randint(0, WINHEIGHT - FOODSIZE)
        self.rect = pygame.Rect(self.x, self.y, FOODSIZE, FOODSIZE)


# Check if a's corners are inside b (Note to self: What a sexy idea!)
def doRectsOverlap(rect1, rect2):
    for a, b in [(rect1, rect2), (rect2, rect1)]:
        if ((isPointInsideRect(a.left, a.top, b))       or
            (isPointInsideRect(a.left, a.bottom, b))    or
            (isPointInsideRect(a.right, a.top, b))      or
            (isPointInsideRect(a.right, a.bottom, b))):
            return True

    return False

def isPointInsideRect(x, y, rect):
    # Determines if a point is inside a rectangle.
    if (x > rect.left)      \
    and (x < rect.right)    \
    and (y > rect.top)      \
    and (y < rect.bottom):
        return True
    else:
        return False

#def generateFood(FOODSIZE, WINWIDTH, WINHEIGHT):
#    x = random.randint(0, WINWIDTH  - FOODSIZE)
#    y = random.randint(0, WINHEIGHT - FOODSIZE)
#    return pygame.Rect(x,y,FOODSIZE,FOODSIZE)

# set up pygame
pygame.init()
mainClock = pygame.time.Clock()

# set up the window
WINWIDTH = 400
WINHEIGHT = 400
windowSurface = pygame.display.set_mode((WINWIDTH,WINHEIGHT), 0, 32)
pygame.display.set_caption('Collision Detection')

# set up direction variables
DOWNLEFT = 1
DOWNRIGHT = 3
UPLEFT = 7
UPRIGHT = 9
MOVESPEED = 4

# set up the colors
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
WHITE = (255, 255, 255)

# set up the bouncer and food data structures
foodCounter = 0
NEWFOOD = 40
FOODSIZE = 20

bouncer = Bouncer()
foods = [Food(FOODSIZE, WINWIDTH, WINHEIGHT) for i in range(20)]
# foods = [generateFood(FOODSIZE, WINWIDTH, WINHEIGHT) for i in range(20)]

# run the game loop
while True:
    # check for the QUIT event
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()

    foodCounter += 1
    if foodCounter >= NEWFOOD:
        # add new food
        foodCounter = 0
        foods.append(Food(FOODSIZE,WINWIDTH,WINHEIGHT))

    # draw the black background onto the surface
    windowSurface.fill(BLACK)

    # move the bouncer data structure
    bouncer.move()

    # check if the bouncer has moved out of the window
    bouncer.reposition_if_barrier_hit()

    # draw the bouncer onto the surface
    pygame.draw.rect(windowSurface, WHITE, bouncer.rect)

    # check if the bouncer has intersected with any food squares.
    for food in foods:
        if doRectsOverlap(bouncer.rect, food.rect):
            foods.remove(food)

    # draw the food
    # for i in range(len(foods)):
    for food in foods:
        pygame.draw.rect(windowSurface, GREEN, food.rect)

    # draw the window onto the screen
    pygame.display.update()
    mainClock.tick(40)
