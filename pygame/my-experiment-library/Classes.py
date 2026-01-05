#!/usr/bin/python2 -B

from __future__ import division, print_function
import os, re, time, pygame
from pygame.color import Color
from threading import Thread


class Experiment(object):

    def __init__(self, w = 600, h = 600):
        pygame.init()
        pygame.font.init()
        pygame.mixer.init()
        self.beg_t = time.clock()
        self.__init_log()
        self.__init_screen(w, h)

        self.done   = False
        self.pressedkeys = []
        self.index  = 0
        self.slides = []
        self.slide  = None

    def __init_log(self):
        if not os.path.exists("results"): os.mkdir("results")
        fn  = "results/log-%s"%re.sub('[ +:]','-',time.asctime()).lower()
        self.logfile = open(fn, "w")

    def __init_screen(self, w, h):
        self.screen = pygame.display.set_mode((w, h))

    def set_caption(self, caption):
        pygame.display.set_caption(caption)

    def play_music(self, music_file):
        self.music = pygame.mixer.Sound(music_file)
        self.music.play()

    def log(self, data):
        self.logfile.write(data)

    def destruct(self):
        self.music.stop()
        self.end_t = time.clock()
        self.log("Duration: %s seconds\n" % (self.end_t - self.beg_t))
        self.logfile.close()
        pygame.quit()

    # Stuff that was previously in the States class
    def add_slide(self, slide):
        self.slides.append(slide)
        if self.slide is None: self.slide = self.slides[0]

    def goToNextSlide(self):
        try: self.index += 1; self.slide = self.slides[self.index]
        except IndexError:    self.done  = True

    def goToPrevSlide(self):
        if (self.index == 0): pass
        else: self.index -= 1; self.slide  = self.slides[self.index]

    def handle_key(self, event):
        if   event.key == pygame.K_SPACE:       self.goToNextSlide()
        elif event.key == pygame.K_BACKSPACE:   self.goToPrevSlide()



class Slide(object):
    def __init__(self, screen,
                    bg_path         = "data/background.jpg", 
                    msg             = None,
                    defaultButton   = True,
                    misc            = []
                ):

        self.screen     = screen
        self.objects    = []

        self.background = Background(screen, path = bg_path)
        self.objects.append(self.background)

        # Optional slide elements
        if msg is not None:
            self.text = Text(screen, msg)
            self.objects.append(self.text)

        if defaultButton:
            self.button = Button(screen)
            self.objects.append(self.button)

        self.misc = misc
        [self.objects.append(obj) for obj in self.misc]

        self.hero = Hero(screen)
        self.objects.append(self.hero)
        

    def update(self, exp):
        [obj.update(exp) for obj in self.objects 
            if hasattr(obj, 'update')]

    def draw(self, screen):
        [obj.draw(screen) for obj in self.objects]



# Abstract Base Class
class Clickable(object):

    def didEventClickMe(self, event):
        x, y = event.pos
        self.rect = pygame.Rect(self.x, self.y, self.w, self.h)
        if self.rect.collidepoint(x, y): return True
        else:                            return False

    def onClick(self):
        print("This is meant to be overridden!")

    def handle(self, event, exp):
        if self.didEventClickMe(event): self.onClick(exp)


# The x and y position of a button measures the position of
# its *center* on a normalized scale, ranging from 0 to 1.
class Button(Clickable):

    def __init__(self, screen, w = None, h = None, 
                 msg = "Click me!", position = None, 
                 bgcolor = Color("grey25")):

        self.screen = screen
        self.s = s = screen.get_bounding_rect()
        self.fontsize = int(round(s.h / 28))

        if w == None: w = s.w / 5
        if h == None: h = s.h / 10
        self.w, self.h = (w, h)

        if position == None: 
            self.x = s.w * 0.5  -  w / 2
            self.y = s.h * 0.9  -  h / 2
        else:
            self.x = s.w * position[0] -  w / 2
            self.y = s.h * position[1] -  h / 2

        self.rect = pygame.Rect(self.x, self.y, self.w, self.h)
        self.surf = pygame.Surface(self.rect.size)
        self.bgcolor = bgcolor
        self.setLabel(msg)

    def setLabel(self, msg):
        from pygame.font import Font
        self.surf.fill(self.bgcolor)
        font = Font(pygame.font.get_default_font(), self.fontsize)
        text = font.render(msg, True, Color("white"))
        textpos = text.get_rect()
        textpos.centerx = self.surf.get_rect().centerx
        textpos.centery = self.surf.get_rect().centery
        self.surf.blit(text, textpos)

    def onClick(self, exp):
        exp.goToNextSlide()

    def draw(self, screen):
        screen.blit(self.surf, self.rect)


class Hero(Clickable):

    x = 500
    y = 500

    def __init__(self, screen, w = None, h = None):
        self.screen = screen
        self.r = r = screen.get_bounding_rect()
        self.step = r.w/2000

        if w == None: w = int(round(r.w / 8.3))
        if h == None: h = int(round(r.h / 8.3))
        self.w, self.h = (w, h)
        self.image = pygame.image.load("data/hero.png")
        self.image = pygame.transform.scale(self.image, (self.w, self.h))

    def onClick(self, exp):
        cmd = "xcowsay 'Stop that!'"
        Thread(target = os.system, args = (cmd,)).start()

    def update(self, exp):
        if pygame.K_LEFT  in exp.pressedkeys: Hero.x -= self.step
        if pygame.K_RIGHT in exp.pressedkeys: Hero.x += self.step
        if pygame.K_UP    in exp.pressedkeys: Hero.y -= self.step
        if pygame.K_DOWN  in exp.pressedkeys: Hero.y += self.step

    def draw(self, screen):
        screen.blit(self.image, (Hero.x, Hero.y))


class Image(object):

    def __init__(self, screen, path, x = 0.5, y = 0.5, w = 0.3, h = 0.3):
        self.screen = screen
        self.s = s = screen.get_bounding_rect()
        self.w = int(round(w * s.w))
        self.h = int(round(h * s.h))
        self.image = pygame.image.load(path)
        self.image = pygame.transform.scale(self.image, (self.w, self.h))

        self.i = i = self.image.get_bounding_rect()
        self.x = x * s.w  -  i.w / 2
        self.y = y * s.h  -  i.h / 2

    def draw(self, screen):
        screen.blit(self.image, (self.x, self.y))


class Background(object):

    def __init__(self, screen, path = "data/background.jpg"):
        self.screen = screen
        self.x, self.y = (0, 0)
        self.w, self.h = screen.get_size()
        self.image = pygame.image.load(path).convert()
        self.image = pygame.transform.scale(self.image, (self.w, self.h))

    def draw(self, screen):
        screen.blit(self.image, (self.x, self.y))


class Text(object):

    def __init__(self, screen, msg, position = None):
        self.screen = screen
        self.msg = msg
        self.position = position

    def draw(self, screen):
        if self.position == None: self.draw_centered(screen)
        else: self.draw_manually(screen)

    def draw_manually(self, screen):
        fontsize = int(round(screen.get_bounding_rect().h / 25))
        (centerx, centery) = self.position
        font = pygame.font.Font(pygame.font.get_default_font(), fontsize)
        text = font.render(self.msg, True, Color("white"))
        textpos = text.get_rect()
        textpos.centerx = centerx
        textpos.centery = centery
        screen.blit(text, textpos)

    def draw_centered(self, screen):
        fontsize = int(round(screen.get_bounding_rect().h / 25))
        font = pygame.font.Font(pygame.font.get_default_font(), fontsize)
        lines = self.msg.split('\n')
        fontheight = font.get_height()
        msgheight = len(lines) * fontheight
        gapsize = (0.4) * fontheight
        rel_y_pos = - (1/2)*msgheight - (1/2)*(len(lines) * gapsize)
        for line in lines:
            text = font.render(line, True, Color("white"))
            textpos = text.get_rect()
            textpos.centerx = screen.get_rect().centerx
            textpos.centery = screen.get_rect().centery + rel_y_pos
            rel_y_pos += font.get_height() + gapsize
            screen.blit(text, textpos)

