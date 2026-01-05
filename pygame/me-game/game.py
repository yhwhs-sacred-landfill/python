#!/usr/bin/python2

from __future__ import division
import pygame
import os
import math
import time
import glob
import random
from random import randint
from libsprite import isBad, isTouching, isTouchingAnyBads


class Screen:
    taskbar = 48
    width   = 1366
    height  = 768 - taskbar
    columns = 20
    size = (width, height)


class Game:
    enemyrange = 1000


class Rectangle:
    def __init__(self, x, y, w, h):
        self.left = x
        self.top  = y
        self.bottom = y + h
        self.right = x + w


class Sprite:

    List    = []
    width   = int(Screen.width/Screen.columns)
    height  = int(Screen.width/Screen.columns)

    def __init__(self):
        self.direction = 1
        self.slowness = 1
        self.x = 0
        self.y = 0
        self.width  = Sprite.width
        self.height = Sprite.height
        Sprite.List.append(self)

    def getRectangle(self):
        return Rectangle(self.x, self.y, self.width, self.height)

    def setImage(self, imagepath, size = None):
        if size == None: size = (self.width, self.height)
        img = pygame.image.load(imagepath)
        self.image = pygame.transform.scale(img, size)


class Player(Sprite):

    List        = []
    number      = 1
    max_bullets = 5

    def __init__(self):
        Sprite.__init__(self)
        self.setImage("images/player-1.png")
        self.x = Screen.width / 2
        self.y = Screen.height - self.height
        self.sx = 0
        self.sy = 0
        self.speed = 2

        self.bullets = []
        self.max_bullets = Player.max_bullets
        self.score = 0

        Player.List.append(self)
        Player.number += 1

    def update(self):
        newx = self.x + self.sx
        newy = self.y + self.sy
        if(newx >= 0)and(newx<=Screen.width -self.width):  self.x = newx
        if(newy >= 0)and(newy<=Screen.height-self.height): self.y = newy

    def unregister(self):
        Player.List.remove(self)
        Sprite.List.remove(self)
        for bullet in self.bullets:
            bullet.unregister()


class Bullet(Sprite):

    def __init__(self, player):
        Sprite.__init__(self)

        self.player = player
        self.x = player.x + (player.width / 2)
        self.y = player.y
        self.player.bullets.append(self)
        self.speed = 3

        # Set bullet image
        w = int(Sprite.width  / 6)
        h = int(Sprite.height / 4)
        self.setImage("images/misc-bullet.png", size = (w,h))


    def update(self):

        # for sprite in Sprite.List:
        #    if isBad(sprite) & isTouching(self, sprite):
        #        Sprite.List.remove(sprite)
        #        # ex.play()
        #        if isinstance(sprite, Enemy):
        #            self.player.score += sprite.killscore
    
        # if (self.y < 0) or isTouchingAnyBads(self):
        #     Sprite.List.remove(self)
        #     self.player.bullets.remove(self)

        if (self.y < 0):
            self.unregister()

        self.y -= self.speed

    def unregister(self):
        self.player.bullets.remove(self)
        Sprite.List.remove(self)


class Enemy(Sprite):

    List = []
    images = glob.glob("images/enemy*.png")
    maxspeed = 3

    def __init__(self):
        Sprite.__init__(self)
        self.setImage(random.choice(Enemy.images))

        # Enemy starts at a random position
        self.x = randint(0, Screen.width - self.width)
        self.y = randint(self.height, int(Screen.height/2))

        # Randomly determine the enemy's speed
        self.speed = randint(1, Enemy.maxspeed)

        Enemy.List.append(self)

    def update(self):
        # if randint(1, 5000) == 1:
        #     enemybullet = EnemyBullet()
        #     enemybullet.x = self.x + 15
        #     enemybullet.y = self.y + 30
        # if toggle % self.slowness == 0:

        # If we hit a wall, start moving the other way
        if   (self.x < 0):                          self.direction =  1
        elif (self.x > Screen.width - self.width):  self.direction = -1

        # if   (self.y < Screen.height + 150): self.x += self.direction
        self.x += self.speed * (self.direction)
        self.y += self.speed * (0.1)

        if self.y > Screen.height: 
            self.unregister()

    def unregister(self):
        Sprite.List.remove(self)
        Enemy.List.remove(self)

def draw_frame(bgimg):
    pygame.draw.rect(screen, (0, 0, 0), screen.get_rect())
    screen.blit(bgimg, (0, 0))

    for sprite in Sprite.List:
        screen.blit(sprite.image, (sprite.x, sprite.y))
    pygame.display.flip()


def update_sprites():
    for sprite in Sprite.List:
        sprite.update()


pygame.init()

# screen
pygame.display.set_caption('Blaysonia')
screen = pygame.display.set_mode(Screen.size) # screen appears

bgpath = pygame.image.load("images/bg-space.jpg").convert()
bgimg  = pygame.transform.scale(bgpath, Screen.size)

# font
pygame.font.init()
font = pygame.font.Font(pygame.font.get_default_font(), 20)

# sounds
pygame.mixer.init()
music = pygame.mixer.Sound("sounds/soundtrack-chrono-1.wav")
music.play()

player = Player()
lastupdate = time.time()



for x in range(5): Enemy()

done = False
while not done:

    for event in pygame.event.get():
        if randint(1, Game.enemyrange) == 1:
            Enemy()

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                if len(player.bullets) <= player.max_bullets:
                    Bullet(player)
            if event.key == pygame.K_LEFT:  player.sx = -player.speed
            if event.key == pygame.K_RIGHT: player.sx =  player.speed
            if event.key == pygame.K_UP:    player.sy = -player.speed
            if event.key == pygame.K_DOWN:  player.sy =  player.speed

        elif event.type == pygame.KEYUP:
            if ((event.key == pygame.K_LEFT)  and (player.sx < 0)) \
            or ((event.key == pygame.K_RIGHT) and (player.sx > 0)):
                player.sx = 0
            if ((event.key == pygame.K_UP)    and (player.sy < 0)) \
            or ((event.key == pygame.K_DOWN)  and (player.sy > 0)):
                player.sy = 0

        elif event.type == pygame.QUIT:
            done = True

    draw_frame(bgimg)
    update_sprites()


pygame.quit()


