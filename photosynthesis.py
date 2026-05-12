from manim import *
import numpy as np

# ── helpers ────────────────────────────────────────────────────────────────

def make_car(color="#e74c3c", label=""):
    body    = RoundedRectangle(width=2.0, height=0.75, corner_radius=0.12,
                               fill_color=color, fill_opacity=1, stroke_width=0)
    cabin   = RoundedRectangle(width=1.1, height=0.50, corner_radius=0.1,
                               fill_color=color, fill_opacity=1, stroke_width=0)
    cabin.next_to(body, UP, buff=-0.05).shift(LEFT*0.15)
    win     = RoundedRectangle(width=0.78, height=0.32, corner_radius=0.06,
                               fill_color="#87ceeb", fill_opacity=0.8,
                               stroke_width=0)
    win.move_to(cabin.get_center())
    w1      = Circle(radius=0.27, fill_color="#222", fill_opacity=1,
                     stroke_color="#555", stroke_width=2)
    w2      = w1.copy()
    w1.move_to(body.get_left() +RIGHT*0.45+DOWN*0.35)
    w2.move_to(body.get_right()+LEFT*0.45+DOWN*0.35)
    hub1    = Circle(radius=0.10, fill_color="#aaa", fill_opacity=1,
                     stroke_width=0).move_to(w1)
    hub2    = hub1.copy().move_to(w2)
    lbl     = Text(label, font_size=18, color=WHITE).move_to(body.get_center())
    return VGroup(body, cabin, win, w1, w2, hub1, hub2, lbl)


def road(y=-2.3):
    r = Rectangle(width=15, height=0.55, fill_color="#2c2c2c",
                  fill_opacity=1, stroke_width=0).move_to([0, y, 0])
    stripe = DashedLine(LEFT*7, RIGHT*7, color="#FFD700",
                        dash_length=0.4, dashed_ratio=0.5,
                        stroke_width=2).move_to([0, y, 0])
    return VGroup(r, stripe)


# ── Scene 1: Inertia ───────────────────────────────────────────────────────

class Law1Inertia(Scene):
    def construct(self):
        self.camera.background_color = "#0d0d2b"

        banner = Text("Newton's Laws of Motion", font_size=46, color="#ffd700",
                      weight=BOLD)
        self.play(Write(banner)); self.wait(0.4)
        self.play(banner.animate.scale(0.55).to_edge(UP, buff=0.15))

        law1_txt = Text("Law I — Inertia", font_size=36, color="#a0c4ff",
                        weight=BOLD)
        desc = Text("An object keeps its state of rest or uniform motion\n"
                    "unless acted upon by an external force.",
                    font_size=21, color="#cce0ff", line_spacing=1.3)
        desc.next_to(law1_txt, DOWN, buff=0.25)
        card = VGroup(law1_txt, desc)
        self.play(FadeIn(card, shift=UP*0.4)); self.wait(0.8)
        self.play(FadeOut(card))

        rd = road(); self.play(FadeIn(rd))

        car = make_car("#e74c3c", ""); car.move_to(LEFT*5.5+DOWN*1.85)
        self.play(FadeIn(car))

        vel_arr = Arrow(car.get_right(), car.get_right()+RIGHT*1.5,
                        color="#2ecc71", buff=0, stroke_width=3)
        vel_lbl = MathTex(r"v = \text{const}", font_size=26,
                          color="#2ecc71").next_to(vel_arr, UP, buff=0.1)
        self.play(GrowArrow(vel_arr), Write(vel_lbl))

        # Car moves; vel arrow tracks it
        self.play(
            car.animate.shift(RIGHT*10.5),
            vel_arr.animate.shift(RIGHT*10.5),
            vel_lbl.animate.shift(RIGHT*10.5),
            run_time=2.2, rate_func=linear
        )
        self.play(FadeOut(car, vel_arr, vel_lbl, rd))
        self.wait(0.4)


class Law2Force(Scene):
    def construct(self):
        self.camera.background_color = "#0d0d2b"

        title = Text("Law II — F = ma", font_size=36, color="#ffd700",
                     weight=BOLD).to_edge(UP, buff=0.25)
        self.play(Write(title))

        eq = MathTex(r"F = m \cdot a", font_size=72, color="#ffd700")
        self.play(GrowFromCenter(eq)); self.wait(0.5)
        self.play(eq.animate.scale(0.6).shift(UP*2.0))

        rd = road(); self.play(FadeIn(rd))

        # Two cars: same force, different mass
        car_light = make_car("#3498db", "m=1kg")
        car_heavy  = make_car("#e67e22", "m=5kg")
        car_light.move_to(LEFT*4.0 + DOWN*1.85)
        car_heavy.move_to(LEFT*4.0 + DOWN*1.85 + DOWN*1.1)

        f_arr1 = Arrow(car_light.get_left()+LEFT*1.5, car_light.get_left(),
                       color="#e74c3c", buff=0, stroke_width=3)
        f_arr2 = Arrow(car_heavy.get_left()+LEFT*1.5, car_heavy.get_left(),
                       color="#e74c3c", buff=0, stroke_width=3)
        f_lbl  = Text("Same F", font_size=20, color="#e74c3c"
                      ).next_to(f_arr1, UP, buff=0.05)

        self.play(FadeIn(car_light), FadeIn(car_heavy),
                  GrowArrow(f_arr1), GrowArrow(f_arr2), Write(f_lbl))

        # Light car moves faster
        self.play(
            car_light.animate.shift(RIGHT*7.0),
            f_arr1.animate.shift(RIGHT*7.0),
            car_heavy.animate.shift(RIGHT*2.2),
            f_arr2.animate.shift(RIGHT*2.2),
            f_lbl.animate.shift(RIGHT*4.5),
            run_time=2.0, rate_func=linear
        )
        accel_note = Text("Higher mass → less acceleration", font_size=22,
                          color="#ffd700").move_to(DOWN*3.2)
        self.play(Write(accel_note)); self.wait(0.8)
        self.play(FadeOut(car_light, car_heavy, f_arr1, f_arr2,
                          f_lbl, accel_note, rd))


class Law3Reaction(Scene):
    def construct(self):
        self.camera.background_color = "#0d0d2b"

        title = Text("Law III — Action & Reaction", font_size=36,
                     color="#ffd700", weight=BOLD).to_edge(UP, buff=0.25)
        self.play(Write(title))

        # Two blocks colliding
        block_A = Square(side_length=1.1, fill_color="#3498db",
                         fill_opacity=1, stroke_width=0)
        block_B = Square(side_length=1.1, fill_color="#e74c3c",
                         fill_opacity=1, stroke_width=0)
        lbl_A   = Text("A", font_size=32, color=WHITE, weight=BOLD
                       ).move_to(block_A)
        lbl_B   = Text("B", font_size=32, color=WHITE, weight=BOLD
                       ).move_to(block_B)
        block_A.shift(LEFT*3.0); lbl_A.shift(LEFT*3.0)
        block_B.shift(RIGHT*3.0); lbl_B.shift(RIGHT*3.0)
        grp_A = VGroup(block_A, lbl_A)
        grp_B = VGroup(block_B, lbl_B)

        self.play(FadeIn(grp_A), FadeIn(grp_B))

        arr_A = Arrow(LEFT*3.0, LEFT*1.6, color="#2ecc71", buff=0,
                      stroke_width=3)
        arr_B = Arrow(RIGHT*3.0, RIGHT*1.6, color="#e67e22", buff=0,
                      stroke_width=3)
        self.play(GrowArrow(arr_A), GrowArrow(arr_B))

        # Approach
        self.play(grp_A.animate.shift(RIGHT*1.5),
                  grp_B.animate.shift(LEFT*1.5),
                  arr_A.animate.shift(RIGHT*1.5),
                  arr_B.animate.shift(LEFT*1.5),
                  run_time=1.0, rate_func=linear)

        # Flash on collision
        impact = Flash(ORIGIN, color=YELLOW, num_lines=16,
                       line_length=0.6, flash_radius=0.8)
        self.play(impact)

        # Rebound
        react_A = Arrow(ORIGIN+LEFT*0.55, LEFT*2.5, color="#ff6666",
                        buff=0, stroke_width=3)
        react_B = Arrow(ORIGIN+RIGHT*0.55, RIGHT*2.5, color="#ff9944",
                        buff=0, stroke_width=3)
        self.play(GrowArrow(react_A), GrowArrow(react_B))
        self.play(grp_A.animate.shift(LEFT*2.0),
                  grp_B.animate.shift(RIGHT*2.0),
                  run_time=0.9, rate_func=linear)

        law3_eq = MathTex(r"F_{AB} = -F_{BA}", font_size=52,
                          color="#ffd700").move_to(DOWN*2.5)
        self.play(Write(law3_eq))
        self.play(Flash(law3_eq, color=YELLOW, num_lines=12))
        self.wait(1.0)


class NewtonLawsVideo(Scene):
    def construct(self):
        for SceneClass in [Law1Inertia, Law2Force, Law3Reaction]:
            SceneClass.construct(self)
            self.clear()
            self.wait(0.2)
