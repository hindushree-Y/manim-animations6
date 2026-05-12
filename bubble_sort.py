from manim import *
import numpy as np

PLANET_DATA = [
    # name,     radius, orbit_r, color,      period(s), tilt
    ("Mercury",  0.09,  1.40,  "#b5b5b5",  1.2,  0),
    ("Venus",    0.15,  1.95,  "#e8cda0",  2.0,  0),
    ("Earth",    0.17,  2.60,  "#4287f5",  2.8,  23.5),
    ("Mars",     0.12,  3.25,  "#c1440e",  3.8,  25),
    ("Jupiter",  0.38,  4.50,  "#c88b3a",  6.5,  3),
    ("Saturn",   0.30,  5.60,  "#e8d5a3",  9.0,  27),
]


class SolarSystemVideo(Scene):
    def construct(self):
        self.camera.background_color = "#000510"

        # ── Starfield ─────────────────────────────────────────────────────
        np.random.seed(7)
        stars = VGroup(*[
            Dot([np.random.uniform(-7.5,7.5),
                 np.random.uniform(-4.2,4.2), 0],
                radius=np.random.uniform(0.008, 0.032),
                color=WHITE,
                fill_opacity=np.random.uniform(0.3, 1.0))
            for _ in range(200)
        ])
        self.add(stars)

        # ── Title ─────────────────────────────────────────────────────────
        title = Text("The Solar System", font_size=52, color="#ffd700",
                     weight=BOLD)
        self.play(Write(title), run_time=0.9); self.wait(0.4)
        self.play(title.animate.scale(0.5).to_edge(UP, buff=0.12))

        # ── Sun ───────────────────────────────────────────────────────────
        sun_glow2 = Circle(radius=0.80, fill_color="#FF4500",
                           fill_opacity=0.18, stroke_width=0)
        sun_glow1 = Circle(radius=0.60, fill_color="#FF8C00",
                           fill_opacity=0.35, stroke_width=0)
        sun_body  = Circle(radius=0.42, fill_color="#FDB813",
                           fill_opacity=1.0,
                           stroke_color="#FF8C00", stroke_width=2)
        sun_lbl   = Text("Sun", font_size=14, color="#FDB813").shift(DOWN*0.65)
        sun_group = VGroup(sun_glow2, sun_glow1, sun_body)

        self.play(GrowFromCenter(sun_group), run_time=1.0)
        self.play(FadeIn(sun_lbl))

        # Pulsing glow
        self.play(
            sun_glow1.animate.scale(1.25).set_fill(opacity=0.22),
            sun_glow2.animate.scale(1.20).set_fill(opacity=0.10),
            run_time=0.7)
        self.play(
            sun_glow1.animate.scale(1/1.25).set_fill(opacity=0.35),
            sun_glow2.animate.scale(1/1.20).set_fill(opacity=0.18),
            run_time=0.7)

        # ── Orbits & planets ──────────────────────────────────────────────
        orbit_circles = VGroup()
        planet_mobs   = []
        planet_lbls   = []
        planet_rings  = []

        for name, pr, orb, col, period, tilt in PLANET_DATA:
            orbit = Circle(radius=orb, color=WHITE,
                           stroke_opacity=0.18, stroke_width=1)
            orbit_circles.add(orbit)

            planet = Circle(radius=pr, fill_color=col,
                            fill_opacity=1.0,
                            stroke_color=WHITE, stroke_width=0.6)
            planet.move_to(RIGHT * orb)
            planet_mobs.append(planet)

            lbl = Text(name, font_size=11, color="#cccccc")
            lbl.next_to(planet, UP, buff=0.06)
            planet_lbls.append(lbl)

            # Saturn ring
            if name == "Saturn":
                ring = Ellipse(width=pr*4.0, height=pr*1.2,
                               color="#c8a878", stroke_width=1.8,
                               fill_opacity=0)
                ring.move_to(planet.get_center())
                planet_rings.append((name, ring))

            # Earth continents hint
            if name == "Earth":
                cont = Ellipse(width=pr*0.9, height=pr*1.2,
                               fill_color="#2ea04f", fill_opacity=0.9,
                               stroke_width=0)
                cont.move_to(planet.get_center()+LEFT*pr*0.2)
                planet_mobs.append(cont)
                planet_lbls.append(Text("", font_size=1))

        self.play(Create(orbit_circles), run_time=1.2)
        self.play(LaggedStart(*[GrowFromCenter(p) for p in planet_mobs],
                              lag_ratio=0.15), run_time=1.5)
        self.play(LaggedStart(*[FadeIn(l) for l in planet_lbls],
                              lag_ratio=0.1))

        # Saturn ring
        for name, ring in planet_rings:
            idx = [d[0] for d in PLANET_DATA].index(name)
            ring.move_to(planet_mobs[idx].get_center())
            self.play(Create(ring))

        # ── Animate orbits (ValueTracker) ─────────────────────────────────
        time_tracker = ValueTracker(0)

        # Map planet_mobs indices to PLANET_DATA
        real_indices = [i for i, d in enumerate(PLANET_DATA)]

        def orbit_updater(mob, dt):
            t = time_tracker.get_value()
            for k, (name, pr, orb, col, period, tilt) in enumerate(PLANET_DATA):
                angle = t * TAU / period
                new_pos = np.array([orb * np.cos(angle),
                                    orb * np.sin(angle) * 0.38, 0])
                planet_mobs[k].move_to(new_pos)
                planet_lbls[k].next_to(planet_mobs[k], UP, buff=0.06)
                # Saturn ring follows
                for rname, ring in planet_rings:
                    if rname == name:
                        ring.move_to(new_pos)

        # Earth continent follows Earth (index 2)
        def earth_cont_updater(mob, dt):
            angle = time_tracker.get_value() * TAU / PLANET_DATA[2][4]
            orb   = PLANET_DATA[2][2]
            pr    = PLANET_DATA[2][1]
            new_pos = np.array([orb*np.cos(angle),
                                orb*np.sin(angle)*0.38, 0])
            mob.move_to(new_pos + LEFT*pr*0.2)

        # Use always_redraw for planets
        planet_group = VGroup(*planet_mobs)
        planet_group.add_updater(orbit_updater)
        if len(planet_mobs) > len(PLANET_DATA):          # has continent
            planet_mobs[len(PLANET_DATA)].add_updater(earth_cont_updater)

        # ── Animate time forward ──────────────────────────────────────────
        self.add(planet_group)
        self.play(time_tracker.animate.set_value(4.0),
                  run_time=8.0, rate_func=linear)

        # ── Fun facts ─────────────────────────────────────────────────────
        planet_group.remove_updater(orbit_updater)
        facts_title = Text("Did You Know?", font_size=26, color="#ffd700",
                           weight=BOLD).to_edge(DOWN, buff=1.2)
        facts = [
            "Light takes 8 minutes to reach Earth from the Sun",
            "Jupiter is twice as massive as all other planets combined",
            "A year on Mercury is only 88 Earth days",
        ]
        self.play(Write(facts_title))
        for fact in facts:
            ft = Text(fact, font_size=18, color="#ccddff")
            ft.next_to(facts_title, DOWN, buff=0.2)
            self.play(FadeIn(ft, shift=UP*0.2), run_time=0.7)
            self.wait(0.9)
            self.play(FadeOut(ft), run_time=0.4)

        self.wait(0.6)
