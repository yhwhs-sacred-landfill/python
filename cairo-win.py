#!/usr/bin/python3

import cairo
from math import pi, sin, cos
import sys

class Diagram(object):

    def __init__(self, filename, width, height, alpha, mask = None):

        self.filename = "{filename}.svg".format(**locals())

        # NOTE: cairo.SVGSurface(filename, width, height)
        self.surface = cairo.SVGSurface(self.filename, width, height)

        # NOTE: cairo.Context(cairo_surface_instance)
        cr = self.cr = cairo.Context(self.surface)

        cr.scale(width, height)

        cr.set_line_width(0.01)

        # cr.save()

        ### cairo.Matrix -> Linear transformation ###
        # cairo.Matrix(a,b,c,d,e,f) is the linear transformation:
        # ┌─    ─┐┌─ ─┐     ┌─ ─┐
        # │ a  b ││ x │     │ e │
        # │      ││   │  +  │   │
        # │ c  d ││ y │     │ f │
        # └─    ─┘└─ ─┘     └─ ─┘
        # All in relative coordinates,
        # All relative to the top left of the screen
        # Hooray for figuring this out with no documentation :D
        #
        # NOTE: After a call to cr.transform(cr.Matrix(*args)),
        # all coordinates are relative (still), but now in
        # the transformed system! So 0.9 is 90% in the *transformed*
        # space. This actually makes things amazingly nice to work with.

        # cr.transform(cairo.Matrix(0.4, 0.0, 0.0, 0.5, 0.1, 0.1))
        cr.transform(cairo.Matrix(0.6, 0.0, 0.3, 0.5, 0.05, 0.25))

        # Seems to rotate the top right corner relative to the top
        # left corner, which acts as the "origin"
        # cr.rotate(-pi/16)

        cr.push_group()

        ### THE INSIDE ###

        N = 50
        def paintring(ring):
            dx      = ring/(2*N)
            opacity = ring/N
            cr.rectangle(dx, dx, 1-2*dx, 1-2*dx)
            cr.set_source_rgba(0.2+dx/2, 0.5+dx/2, 0.5-dx/2, opacity)
            cr.fill()

            # If we're k 5th's of the way through, draw a line
            if ring in range(0, N, int(N/5)):
                cr.save()
                t = (pi)*(ring/N)
                cr.translate(0.5, 0.5)
                cr.transform(cairo.Matrix(
                    cos(t), sin(t), -sin(t), cos(t), 0, 0
                ))
                cr.set_source_rgba(0.5, 0, 0, 0.8*opacity)
                cr.rectangle(dx, dx, 1-2*dx, 1-2*dx)
                cr.stroke()
                cr.restore()

            #cr.fill()

        for ring in range(N):
            paintring(ring)

        ### THE LINE ###
        # cr.set_source_rgb(0, 0, 0)
        # cr.rectangle(0.1, 0.1, 0.8, 0.8)
        # cr.stroke()

        ### PAINTING IT ALL
        cr.pop_group_to_source()
        cr.paint_with_alpha(alpha[0])

        # cr.restore()

        # Closes the file and such
        # cr.show_page()
        # self.surface.finish()

        return


if __name__ == '__main__':
    size = 120
    Diagram('dst', size, size, [1.00, 0.15, 0.15])
