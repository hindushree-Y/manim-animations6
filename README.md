from manim import *
import numpy as np

class WaterMoleculeVideo(Scene):
    def construct(self):
        self.camera.background_color = "#04111f"

        # ── Title ──────────────────────────────────────────────────────────
        title = Text("Formation of Water  H₂O", font_size=48,
                     color="#64b5f6", weight=BOLD)
        self.play(Write(title)); self.wait(0.5)
        self.play(title.animate.scale(0.55).to_edge(UP, buff=0.18))

        # ── Helper: atom ───────────────────────────────────────────────────
        def atom(label, radius, body_color, text_color=WHITE,
                 font_size=30, pos=ORIGIN):
            body = Circle(radius=radius, fill_color=body_color,
                          fill_opacity=1,
                          stroke_color=WHITE, stroke_width=1.5)
            lbl  = Text(label, font_size=font_size,
                        color=text_color, weight=BOLD)
            body.move_to(pos); lbl.move_to(pos)
            return VGroup(body, lbl)

        # ── Hydrogen atoms (×2) ────────────────────────────────────────────
        h_info = Text("Hydrogen (H)  —  1 electron", font_size=24,
                      color="#a0cfff").move_to(UP*1.4)
        self.play(FadeIn(h_info))

        H1 = atom("H", 0.45, "#1565c0", font_size=26, pos=LEFT*3.0)
        H2 = atom("H", 0.45, "#1565c0", font_size=26, pos=RIGHT*3.0)
        e1 = Dot(color="#FFD700", radius=0.1).move_to(H1[0].get_top()+UP*0.05)
        e2 = Dot(color="#FFD700", radius=0.1).move_to(H2[0].get_top()+UP*0.05)
        e1_lbl = Text("1e⁻", font_size=14, color="#FFD700"
                      ).next_to(e1, UP, buff=0.04)
        e2_lbl = Text("1e⁻", font_size=14, color="#FFD700"
                      ).next_to(e2, UP, buff=0.04)

        self.play(LaggedStart(GrowFromCenter(H1), GrowFromCenter(H2),
                              lag_ratio=0.3))
        self.play(FadeIn(e1), FadeIn(e2),
                  FadeIn(e1_lbl), FadeIn(e2_lbl))

        # Orbit electrons
        for _ in range(2):
            self.play(
                Rotate(e1, angle=TAU, about_point=H1[0].get_center()),
                Rotate(e2, angle=TAU, about_point=H2[0].get_center()),
                run_time=1.0, rate_func=linear
            )
        self.play(FadeOut(h_info, e1_lbl, e2_lbl))

        # ── Oxygen atom ────────────────────────────────────────────────────
        o_info = Text("Oxygen (O)  —  6 valence electrons (needs 2 more)",
                      font_size=22, color="#ef9a9a").move_to(DOWN*2.2)
        O = atom("O", 0.75, "#b71c1c", font_size=36, pos=ORIGIN)
        o_electrons = VGroup(*[
            Dot(color="#FFD700", radius=0.1
                ).move_to(O[0].get_center()+RIGHT*0.85*np.cos(k*60*DEGREES)
                          +UP*0.85*np.sin(k*60*DEGREES))
            for k in range(6)
        ])
        self.play(FadeIn(o_info))
        self.play(GrowFromCenter(O))
        self.play(LaggedStart(*[FadeIn(e) for e in o_electrons], lag_ratio=0.1))
        self.wait(0.4)
        self.play(FadeOut(o_info))

        # ── Bond formation ─────────────────────────────────────────────────
        bond_info = Text("Covalent Bonds Form!", font_size=30,
                         color="#a8ff78", weight=BOLD).move_to(DOWN*2.5)
        self.play(Write(bond_info))

        # Move H atoms toward O
        self.play(
            H1.animate.move_to(LEFT*1.55 + DOWN*0.55),
            H2.animate.move_to(RIGHT*1.55 + DOWN*0.55),
            e1.animate.move_to(LEFT*1.1 + DOWN*0.15),
            e2.animate.move_to(RIGHT*1.1 + DOWN*0.15),
            run_time=1.4
        )

        # Bond lines
        bond1 = Line(O[0].get_center(), H1[0].get_center(),
                     color="#aaddff", stroke_width=4)
        bond2 = Line(O[0].get_center(), H2[0].get_center(),
                     color="#aaddff", stroke_width=4)
        self.play(Create(bond1), Create(bond2))

        # Flash the molecule
        mol_group = VGroup(O, H1, H2, bond1, bond2, e1, e2, *o_electrons)
        self.play(Flash(O[0].get_center(), color="#64b5f6",
                        num_lines=18, line_length=0.5, flash_radius=1.1))
        self.play(FadeOut(bond_info))

        # ── Bond angle label ───────────────────────────────────────────────
        angle_arc = Arc(radius=0.6, start_angle=-45*DEGREES,
                        angle=90*DEGREES, color="#ffd700",
                        stroke_width=2).move_to(O[0].get_center())
        angle_lbl = MathTex(r"104.5°", font_size=26,
                            color="#ffd700").next_to(angle_arc, DOWN, buff=0.1)
        self.play(Create(angle_arc), Write(angle_lbl))

        # ── Dipole moment arrow ────────────────────────────────────────────
        dipole = Arrow(O[0].get_center()+UP*0.1,
                       O[0].get_center()+UP*1.4,
                       color="#ef9a9a", buff=0, stroke_width=3)
        dipole_lbl = Text("δ⁻  (partial negative)",
                          font_size=19, color="#ef9a9a"
                          ).next_to(dipole, RIGHT, buff=0.12)
        h_pos_lbl  = Text("δ⁺", font_size=20,
                          color="#aaddff").move_to(H1[0].get_center()+DOWN*0.55)
        h_pos_lbl2 = h_pos_lbl.copy().move_to(H2[0].get_center()+DOWN*0.55)
        self.play(GrowArrow(dipole), Write(dipole_lbl),
                  Write(h_pos_lbl), Write(h_pos_lbl2))

        # ── Polarity visualization ──────────────────────────────────────────
        self.play(Indicate(O, color="#ef9a9a", scale_factor=1.2))

        # ── Spin the molecule ──────────────────────────────────────────────
        spin_group = VGroup(O, H1, H2, bond1, bond2,
                            angle_arc, angle_lbl, *o_electrons,
                            e1, e2, dipole, dipole_lbl,
                            h_pos_lbl, h_pos_lbl2)
        self.play(Rotate(spin_group, angle=TAU*0.25, run_time=1.3))

        # ── Properties banner ──────────────────────────────────────────────
        self.play(spin_group.animate.shift(LEFT*2.5+UP*0.3).scale(0.75))
        props = VGroup(
            Text("Properties of H₂O", font_size=24, color="#64b5f6",
                 weight=BOLD),
            Text("• Polar covalent molecule", font_size=20, color=WHITE),
            Text("• Bond angle: 104.5°",     font_size=20, color=WHITE),
            Text("• Universal solvent",       font_size=20, color=WHITE),
            Text("• Density: 1 g/cm³",       font_size=20, color=WHITE),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        props.move_to(RIGHT*2.5)
        box = SurroundingRectangle(props, color="#64b5f6",
                                   corner_radius=0.2, buff=0.2)
        self.play(Create(box), LaggedStart(*[FadeIn(p, shift=RIGHT*0.2)
                                             for p in props], lag_ratio=0.15))
        self.wait(1.2)
