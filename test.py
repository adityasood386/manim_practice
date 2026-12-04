from manim import *

class test(Scene):
    def construct(self):
        circle = Circle()  # create a circle
        square = Square()  # create a square
        self.add(circle) # for static display without any animation
        self.wait(2)  # wait for a second
        self.add(square.shift(2 * RIGHT))  # add a square to the right of the circle
        self.wait(2)  # wait for a second

        
        triangle = Triangle()

        circle.shift(LEFT)
        square.shift(UP)
        triangle.shift(RIGHT)

        self.add(circle, square, triangle)
        self.wait(1)