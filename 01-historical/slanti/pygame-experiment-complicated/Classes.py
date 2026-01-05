#!/usr/bin/python2 -B

from __future__ import division, print_function
import os
import pygame
from Constants import *
from threading import Thread


# Abstract Base Class
class Clickable:

    def didEventClickMe(self, event):
        x, y = event.pos
        self.rect = pygame.Rect(self.x, self.y, self.w, self.h)
        if self.rect.collidepoint(x, y): return True
        else:                            return False

    def onClick(self):
        print("This is meant to be overridden!")

    def handle(self, event, state):
        if self.didEventClickMe(event): self.onClick(state)


class Button(Clickable):

    DEFAULT_W = 100
    DEFAULT_H = 50

    def __init__(self, screen, w = DEFAULT_W, h = DEFAULT_H, 
                 msg = "Click me!", position = None, bgcolor = DARKGRAY):

        if position == None:
            rect = screen.get_bounding_rect()
            self.x = rect.centerx - w / 2
            self.y = rect.bottom  - h - 50
        else:
            (self.x, self.y) = position

        self.w, self.h = (w, h)

        self.rect = pygame.Rect(self.x, self.y, self.w, self.h)
        self.surf = pygame.Surface(self.rect.size)
        self.bgcolor = bgcolor

        self.setLabel(msg)

    def setLabel(self, msg):
        self.surf.fill(self.bgcolor)
        font = pygame.font.Font(pygame.font.get_default_font(), 19)
        text = font.render(msg, True, WHITE)
        textpos = text.get_rect()
        textpos.centerx = self.surf.get_rect().centerx
        textpos.centery = self.surf.get_rect().centery
        self.surf.blit(text, textpos)

    def onClick(self, state):
        state.goToNextSlide()

    def draw(self, screen):
        screen.blit(self.surf, self.rect)


class Hero(Clickable):

    x = 350
    y = 390

    def __init__(self, w = 60, h = 60):
        self.w, self.h = (w, h)
        self.image = pygame.image.load("pictures/hero.png")
        self.image = pygame.transform.scale(self.image, (self.w, self.h))

    def onClick(self, state):
        cmd = "xcowsay 'Stop that!'"
        Thread(target = os.system, args = (cmd,)).start()

    def update(self, state):
        if pygame.K_LEFT  in state.pressedkeys: Hero.x -= 0.2
        if pygame.K_RIGHT in state.pressedkeys: Hero.x += 0.2
        if pygame.K_UP    in state.pressedkeys: Hero.y -= 0.2
        if pygame.K_DOWN  in state.pressedkeys: Hero.y += 0.2

    def draw(self, screen):
        screen.blit(self.image, (Hero.x, Hero.y))


class Image:

    def __init__(self, path, x = 250, y = 290, w = 100, h = 100):
        self.x, self.y = (x, y)
        self.w, self.h = (w, h)
        self.image = pygame.image.load(path)
        self.image = pygame.transform.scale(self.image, (self.w, self.h))

    def draw(self, screen):
        screen.blit(self.image, (self.x, self.y))


class Background:

    def __init__(self, screen, path = "pictures/background.jpg"):
        self.x, self.y = (0, 0)
        self.image = pygame.image.load(path).convert()
        self.image = pygame.transform.scale(self.image,screen.get_size())

    def draw(self, screen):
        screen.blit(self.image, (self.x, self.y))



class Text:

    def __init__(self, msg, position = None):
        self.msg = msg
        self.position = position

    def draw(self, screen):
        if self.position == None: self.draw_centered(screen)
        else: self.draw_manually(screen)

    def draw_manually(self, screen):
        (centerx, centery) = self.position
        font = pygame.font.Font(pygame.font.get_default_font(), 20)
        text = font.render(self.msg, True, WHITE)
        textpos = text.get_rect()
        textpos.centerx = centerx
        textpos.centery = centery
        screen.blit(text, textpos)

    def draw_centered(self, screen):
        font = pygame.font.Font(pygame.font.get_default_font(), 20)
        lines = self.msg.split('\n')
        fontheight = font.get_height()
        msgheight = len(lines) * fontheight
        gapsize = (0.4) * fontheight
        rel_y_pos = - (1/2)*msgheight - (1/2)*(len(lines) * gapsize)
        for line in lines:
            text = font.render(line, True, WHITE)
            textpos = text.get_rect()
            textpos.centerx = screen.get_rect().centerx
            textpos.centery = screen.get_rect().centery + rel_y_pos
            rel_y_pos += font.get_height() + gapsize
            screen.blit(text, textpos)

