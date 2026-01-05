#!/usr/bin/python3

class Base:

    @classmethod # specifying this is optional
    def __init_subclass__(cls, swallow = 'normal', **kwargs):
        cls.swallow = swallow
        super().__init_subclass__(**kwargs)


class Normal(Base):
    pass

class Fancy(Base, swallow="african"):
    pass


print('Normal.swallow ==', Normal.swallow)
print('Fancy.swallow ==', Fancy.swallow)
