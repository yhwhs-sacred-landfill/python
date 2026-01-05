#!/usr/bin/python2


def isBad(sprite):
    return isinstance(sprite, Enemy) or isinstance(sprite, EnemyBullet)


def isTouching(sprite1, sprite2):
    rect1 = sprite1.getRectangle()
    rect2 = sprite2.getRectangle()
    return not (
        rect1.right  < rect2.left  or 
        rect1.left   > rect2.right or 
        rect1.bottom < rect2.top   or 
        rect1.top    > rect2.bottom )


def isTouchingAnyBads(sprite):
    return any([isTouching(sprite, s) for s in Sprite.List 
        if (isBad(s)) and (s != sprite)])
