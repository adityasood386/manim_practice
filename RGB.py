from manim import *

class RGB(Scene):
    def construct(self):
        # Create a red square
        
        red_square = Square(color=RED, fill_opacity=1)
        self.play(Create(red_square))
        r = Text("Red").move_to(red_square.get_center())
        self.play(Write(r))
        self.wait(1)

        # Create a green square
        green_square = Square(color=GREEN, fill_opacity=1)
        self.play(Create(green_square))
        g = Text("Green").move_to(green_square.get_center())
        self.play(Write(g))
        self.wait(1)

        # Create a blue square
        blue_square = Square(color=BLUE, fill_opacity=1)
        self.play(Create(blue_square))
        b = Text("Blue").move_to(blue_square.get_center())
        self.play(Write(b))
        self.wait(1)

        # Animate the squares
        self.play(
            red_square.animate.shift(UP*2),
            r.animate.shift(UP*2/3),
            green_square.animate.shift(DOWN*2/3),
            g.animate.shift(DOWN*2/3),
            blue_square.animate.shift(RIGHT*2/3),
            b.animate.shift(RIGHT*2/3),
            run_time=2
        )
        self.wait(2)