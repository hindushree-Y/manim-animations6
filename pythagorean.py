from manim import *
import numpy as np

class PhotosynthesisScene(Scene):
    def construct(self):
        self.camera.background_color = "#071a07"

        # ── Title ──────────────────────────────────────────────────────────
        title = Text("Photosynthesis", font_size=52, color="#a8ff78",
                     weight=BOLD)
        sub   = Text("How plants turn light into energy", font_size=26,
                     color="#78ffa8")
        sub.next_to(title, DOWN, buff=0.25)
        title_group = VGroup(title, sub)
        self.play(Write(title), run_time=1.0)
        self.play(FadeIn(sub, shift=UP*0.3))
        self.wait(0.6)
        self.play(title_group.animate.scale(0.55).to_edge(UP, buff=0.2))

        # ── Soil ──────────────────────────────────────────────────────────
        soil = Rectangle(width=14, height=2.2, fill_color="#3b1f0a",
                         fill_opacity=1, stroke_width=0)
        soil.to_edge(DOWN, buff=0)
        self.play(FadeIn(soil))

        # ── Stem ──────────────────────────────────────────────────────────
        stem = Rectangle(width=0.32, height=3.4, fill_color="#2e8b2e",
                         fill_opacity=1, stroke_width=0)
        stem.move_to(ORIGIN + DOWN*0.2)
        self.play(GrowFromEdge(stem, DOWN), run_time=0.9)

        # ── Leaves ────────────────────────────────────────────────────────
        def make_leaf(direction, shift_vec, rot_deg, shade):
            leaf = Ellipse(width=2.8, height=1.0,
                           fill_color=shade, fill_opacity=0.95,
                           stroke_color="#1a5c1a", stroke_width=1.5)
            leaf.rotate(rot_deg * DEGREES)
            leaf.shift(shift_vec)
            vein = Line(leaf.get_left(), leaf.get_right(),
                        color="#1a5c1a", stroke_width=1.2)
            vein.rotate(rot_deg * DEGREES)
            vein.shift(shift_vec)
            return VGroup(leaf, vein)

        leaf_L  = make_leaf(-1, LEFT*1.1 + UP*0.6,  35, "#3cb043")
        leaf_R  = make_leaf( 1, RIGHT*1.1 + UP*0.6, -35, "#4cbe53")
        leaf_T  = make_leaf( 0, UP*1.8,               0,  "#55c45f")
        self.play(LaggedStart(
            GrowFromPoint(leaf_L, stem.get_center()),
            GrowFromPoint(leaf_R, stem.get_center()),
            GrowFromPoint(leaf_T, stem.get_top()),
            lag_ratio=0.25), run_time=1.2)

        # ── Roots ─────────────────────────────────────────────────────────
        root_pts = [
            [ORIGIN+DOWN*1.5, ORIGIN+DOWN*2.8+LEFT*0.8],
            [ORIGIN+DOWN*1.5, ORIGIN+DOWN*3.0],
            [ORIGIN+DOWN*1.5, ORIGIN+DOWN*2.8+RIGHT*0.8],
            [ORIGIN+DOWN*2.0+LEFT*0.4, ORIGIN+DOWN*3.1+LEFT*1.6],
            [ORIGIN+DOWN*2.0+RIGHT*0.4,ORIGIN+DOWN*3.1+RIGHT*1.6],
        ]
        roots = VGroup(*[
            CubicBezier(s, s+DOWN*0.5+(e-s)*0.2,
                        e+(s-e)*0.2+UP*0.3, e,
                        color="#8B5a2b", stroke_width=2.2)
            for s, e in root_pts
        ])
        self.play(LaggedStart(*[Create(r) for r in roots], lag_ratio=0.15))

        # ── Sun ───────────────────────────────────────────────────────────
        sun_body = Circle(radius=0.65, fill_color="#FFD700",
                          fill_opacity=1, stroke_width=0)
        sun_body.move_to(LEFT*5.5 + UP*3.0)
        glow = Circle(radius=0.9, fill_color="#FFA500",
                      fill_opacity=0.35, stroke_width=0)
        glow.move_to(sun_body.get_center())
        rays = VGroup(*[
            Line(ORIGIN, RIGHT*0.55, color="#FFD700", stroke_width=2.5
                 ).rotate(k*45*DEGREES).shift(sun_body.get_center())
            for k in range(8)
        ])
        sun = VGroup(glow, sun_body, rays)
        self.play(GrowFromCenter(sun), run_time=0.8)
        self.play(Rotate(rays, angle=PI/4), run_time=1.5, rate_func=linear)

        # ── Light arrows to leaf ───────────────────────────────────────────
        light_arrows = VGroup(*[
            Arrow(sun_body.get_center() + RIGHT*0.7 + DOWN*(i*0.28),
                  leaf_L.get_center() + RIGHT*0.3 + UP*(0.1-i*0.1),
                  color="#FFD700", buff=0.08,
                  stroke_width=2.5, max_tip_length_to_length_ratio=0.18)
            for i in range(3)
        ])
        self.play(LaggedStart(*[GrowArrow(a) for a in light_arrows],
                              lag_ratio=0.2))

        # ── CO₂ arrows ────────────────────────────────────────────────────
        co2_lbl  = MathTex(r"\text{CO}_2", color="#FF7070",
                           font_size=30).move_to(LEFT*5.2 + UP*0.4)
        co2_arr  = Arrow(LEFT*4.3 + UP*0.4, leaf_L.get_left()+LEFT*0.1,
                         color="#FF7070", buff=0.05, stroke_width=2.5)
        self.play(Write(co2_lbl), GrowArrow(co2_arr))

        # ── Water dots rising up stem ──────────────────────────────────────
        h2o_lbl = MathTex(r"\text{H}_2\text{O}", color="#64b5f6",
                          font_size=30).move_to(RIGHT*3.8 + DOWN*2.5)
        self.play(Write(h2o_lbl))
        for _ in range(3):
            drops = VGroup(*[
                Dot(color="#64b5f6", radius=0.09
                    ).move_to(stem.get_bottom()+UP*(0.05+i*0.35))
                for i in range(6)
            ])
            self.play(FadeIn(drops))
            self.play(drops.animate.shift(UP*2.0), run_time=0.9,
                      rate_func=linear)
            self.play(FadeOut(drops))

        # ── Chloroplast inside leaf ────────────────────────────────────────
        chloro = Ellipse(width=1.1, height=0.55,
                         fill_color="#0d5c0d", fill_opacity=0.85,
                         stroke_color="#1a8a1a", stroke_width=1.5)
        chloro.move_to(leaf_R.get_center())
        grana = VGroup(*[
            Rectangle(width=0.12, height=0.28,
                      fill_color="#0a4a0a", fill_opacity=1,
                      stroke_width=0
                      ).shift(chloro.get_center()+RIGHT*(i*0.22-0.22))
            for i in range(3)
        ])
        self.play(GrowFromCenter(chloro))
        self.play(LaggedStart(*[FadeIn(g) for g in grana], lag_ratio=0.1))
        self.play(Indicate(chloro, color=YELLOW, scale_factor=1.25))

        chloro_lbl = Text("Chloroplast", font_size=18, color="#a8ff78"
                          ).next_to(chloro, RIGHT, buff=0.15)
        self.play(Write(chloro_lbl))

        # ── O₂ bubbles released ───────────────────────────────────────────
        o2_lbl = MathTex(r"\text{O}_2", color="#a0ffb0",
                         font_size=30).move_to(RIGHT*4.5 + UP*2.2)
        self.play(Write(o2_lbl))
        for _ in range(2):
            bubbles = VGroup(*[
                Circle(radius=0.13, fill_color="#a0ffb0", fill_opacity=0.75,
                       stroke_width=1.2, stroke_color="#60ff90"
                       ).move_to(leaf_T.get_top()+RIGHT*(i*0.28-0.28))
                for i in range(5)
            ])
            self.play(LaggedStart(*[GrowFromCenter(b) for b in bubbles],
                                  lag_ratio=0.08))
            self.play(bubbles.animate.shift(UP*1.6+RIGHT*0.8),
                      run_time=0.9, rate_func=linear)
            self.play(FadeOut(bubbles))

        # ── Equation banner ───────────────────────────────────────────────
        eq_bg = RoundedRectangle(width=9.5, height=1.2, corner_radius=0.3,
                                 fill_color="#0a2a0a", fill_opacity=0.92,
                                 stroke_color="#3cb043", stroke_width=1.5)
        eq_bg.move_to(DOWN*3.5)
        eq = MathTex(
            r"6\text{CO}_2 + 6\text{H}_2\text{O} \xrightarrow{\text{light}} "
            r"\text{C}_6\text{H}_{12}\text{O}_6 + 6\text{O}_2",
            font_size=30, color="#a8ff78")
        eq.move_to(eq_bg.get_center())
        self.play(FadeIn(eq_bg), Write(eq), run_time=1.2)
        self.play(Flash(eq, color="#78ffa8", num_lines=14, line_length=0.25))
        self.wait(1.2)


class PhotosynthesisVideo(Scene):
    """Entry point – calls the single scene."""
    def construct(self):
        PhotosynthesisScene.construct(self)
