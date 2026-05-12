from manim import *
import numpy as np

BAR_COLORS = ["#e74c3c","#e67e22","#f1c40f","#2ecc71",
              "#1abc9c","#3498db","#9b59b6","#e91e63"]

class BubbleSortVideo(Scene):
    def construct(self):
        self.camera.background_color = "#07071a"

        # ── Title ──────────────────────────────────────────────────────────
        title = Text("Bubble Sort", font_size=52, color="#7c3aed", weight=BOLD)
        sub   = Text("Visualizing O(n²) comparisons", font_size=26,
                     color="#a78bfa")
        sub.next_to(title, DOWN, buff=0.2)
        self.play(Write(title)); self.play(FadeIn(sub))
        self.wait(0.5)
        self.play(FadeOut(sub), title.animate.scale(0.55).to_edge(UP, buff=0.18))

        # ── Array setup ───────────────────────────────────────────────────
        values   = [5, 3, 8, 1, 9, 2, 7, 4]
        n        = len(values)
        bar_w    = 0.72
        gap      = 0.12
        total_w  = n * (bar_w + gap) - gap
        x_start  = -total_w / 2 + bar_w / 2
        max_h    = 4.5
        y_base   = -1.8

        def bar_height(v): return max_h * v / max(values)

        bars    = []   # Rectangle VGroup
        val_lbl = []   # value label
        idx_lbl = []   # index label
        arr     = list(values)

        def bar_x(i): return x_start + i * (bar_w + gap)

        for i, v in enumerate(arr):
            h   = bar_height(v)
            col = BAR_COLORS[i % len(BAR_COLORS)]
            rect = Rectangle(width=bar_w, height=h,
                             fill_color=col, fill_opacity=0.9,
                             stroke_width=0)
            rect.move_to([bar_x(i), y_base + h/2, 0])
            vlbl = Text(str(v), font_size=22, color=WHITE
                        ).move_to(rect.get_top()+UP*0.22)
            ilbl = Text(str(i), font_size=17, color="#888"
                        ).move_to([bar_x(i), y_base - 0.28, 0])
            bars.append(rect); val_lbl.append(vlbl); idx_lbl.append(ilbl)

        # Y-axis
        y_ax = NumberLine(x_range=[0, 10, 2], length=max_h+0.5,
                          color="#444",
                          include_numbers=False).rotate(PI/2)
        y_ax.move_to(LEFT*(total_w/2+0.5)+UP*(y_base+max_h/2))

        self.play(FadeIn(y_ax))
        self.play(LaggedStart(
            *[AnimationGroup(GrowFromEdge(b, DOWN), FadeIn(v), FadeIn(ix))
              for b, v, ix in zip(bars, val_lbl, idx_lbl)],
            lag_ratio=0.1), run_time=1.4)

        # ── Complexity label ──────────────────────────────────────────────
        big_o = MathTex(r"\mathcal{O}(n^2)", font_size=36,
                        color="#ffd700").to_edge(RIGHT, buff=0.5).shift(UP*2.0)
        self.play(Write(big_o))

        comp_lbl = Text("Comparisons: 0", font_size=22, color="#a78bfa"
                        ).to_edge(RIGHT, buff=0.4).shift(UP*0.8)
        swap_lbl = Text("Swaps: 0",       font_size=22, color="#f87171"
                        ).to_edge(RIGHT, buff=0.4).shift(UP*0.15)
        self.play(FadeIn(comp_lbl), FadeIn(swap_lbl))

        comps = [0]; swaps = [0]

        def update_stats():
            new_cl = Text(f"Comparisons: {comps[0]}", font_size=22,
                          color="#a78bfa").to_edge(RIGHT, buff=0.4).shift(UP*0.8)
            new_sl = Text(f"Swaps: {swaps[0]}", font_size=22,
                          color="#f87171").to_edge(RIGHT, buff=0.4).shift(UP*0.15)
            return new_cl, new_sl

        # ── Comparison indicator ───────────────────────────────────────────
        cmp_arrow = DoubleArrow(LEFT*0.4, RIGHT*0.4, color=YELLOW,
                               stroke_width=2, buff=0, tip_length=0.15)
        cmp_arrow.move_to(UP*2.0)

        # ── Bubble sort loop ───────────────────────────────────────────────
        for i in range(n-1):
            for j in range(n-1-i):
                comps[0] += 1

                # Highlight compared bars
                self.play(
                    bars[j].animate.set_fill(color=YELLOW),
                    bars[j+1].animate.set_fill(color=YELLOW),
                    cmp_arrow.animate.move_to(
                        [bar_x(j)+(bar_w+gap)/2, y_base+max_h+0.35, 0]),
                    run_time=0.18
                )

                cl, sl = update_stats()
                self.play(Transform(comp_lbl, cl), run_time=0.08)

                if arr[j] > arr[j+1]:
                    swaps[0] += 1
                    # Swap in array
                    arr[j], arr[j+1] = arr[j+1], arr[j]

                    # Animate bars swapping positions
                    xi, xj1 = bar_x(j), bar_x(j+1)
                    hi  = bars[j].height
                    hj1 = bars[j+1].height

                    new_bar_j   = bars[j].copy().set_fill(color="#f87171")
                    new_bar_j1  = bars[j+1].copy().set_fill(color="#f87171")

                    self.play(
                        bars[j].animate.move_to([xj1, y_base+hi/2, 0]),
                        val_lbl[j].animate.move_to([xj1, y_base+hi+0.22, 0]),
                        bars[j+1].animate.move_to([xi, y_base+hj1/2, 0]),
                        val_lbl[j+1].animate.move_to([xi, y_base+hj1+0.22, 0]),
                        run_time=0.28
                    )
                    bars[j],   bars[j+1]   = bars[j+1],   bars[j]
                    val_lbl[j],val_lbl[j+1]= val_lbl[j+1],val_lbl[j]

                    sl2, _ = update_stats()
                    self.play(Transform(swap_lbl, sl2), run_time=0.08)

                # Restore colours
                orig_j   = BAR_COLORS[arr.index(arr[j])   % len(BAR_COLORS)]
                orig_j1  = BAR_COLORS[arr.index(arr[j+1]) % len(BAR_COLORS)]
                self.play(
                    bars[j].animate.set_fill(color=BAR_COLORS[j%len(BAR_COLORS)]),
                    bars[j+1].animate.set_fill(color=BAR_COLORS[(j+1)%len(BAR_COLORS)]),
                    run_time=0.12
                )

            # Mark sorted element green
            self.play(bars[n-1-i].animate.set_fill(color="#22c55e"),
                      run_time=0.15)

        # Final element
        self.play(bars[0].animate.set_fill(color="#22c55e"), run_time=0.15)
        self.play(FadeOut(cmp_arrow))

        # ── Sorted banner ─────────────────────────────────────────────────
        done = Text("✓  Array Sorted!", font_size=36, color="#22c55e",
                    weight=BOLD).move_to(DOWN*3.2)
        self.play(Write(done))
        self.play(Flash(done, color="#22c55e", num_lines=14))
        self.wait(1.0)
