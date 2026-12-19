from manim import *


config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9
config.frame_height = 16
config.background_color = "#070b18"
config.frame_rate = 30


PERSIAN_FONT = "Noto Sans Arabic"
CYAN = "#42BDF5"
ORANGE = "#F28C35"
PINK = "#F05F92"
WHITE = "#F7F8FC"
MUTED = "#AAB0C3"
BLUE = "#1B2750"


def persian(text, size=0.42, color=WHITE, weight=NORMAL, font=PERSIAN_FONT):
    return Text(
        text,
        font=font,
        weight=weight,
        font_size=size * 100,
        color=color,
    )


def section_title(title, subtitle=None, accent=CYAN):
    group = VGroup()
    heading = persian(title, size=0.66, weight=BOLD)
    heading.set_color(accent)
    group.add(heading)
    if subtitle:
        sub = persian(subtitle, size=0.32, color=MUTED)
        sub.next_to(heading, DOWN, buff=0.12)
        group.add(sub)
    return group


def neuron_dot(position, radius=0.16, color=CYAN):
    ring = Circle(radius=radius, color=color, stroke_width=5)
    ring.set_fill("#10172A", opacity=1)
    ring.move_to(position)
    dot = Dot(position, radius=radius * 0.18, color=WHITE)
    return VGroup(ring, dot)


class VectorReel(Scene):
    def construct(self):
        self.camera.background_color = config.background_color
        grid = NumberPlane(
            x_range=(-4.5, 4.5, 1),
            y_range=(-8, 8, 1),
            background_line_style={
                "stroke_color": "#17203B",
                "stroke_opacity": 0.30,
                "stroke_width": 1,
            },
        )
        grid.fade(0.2)
        self.add(grid)

        self.biological_scene()
        self.wait(0.35)
        self.play(*[FadeOut(mob) for mob in self.mobjects if mob is not grid], run_time=0.7)
        self.artificial_scene()

    def biological_scene(self):
        title = section_title("نورون زیستی", "از ورودی‌های دندریتی تا آتش‌زنی عصبی", ORANGE)
        title.move_to(UP * 6.95)
        self.play(FadeIn(title, shift=DOWN * 0.20), run_time=0.7)

        soma = neuron_dot(LEFT * 2.55 + UP * 4.75, 0.48, ORANGE)
        nucleus = Circle(radius=0.18, color="#FFB36B", stroke_width=3)
        nucleus.move_to(soma.get_center())
        soma.add(nucleus)

        dendrite_lines = VGroup()
        for angle in np.linspace(PI * 1.08, PI * 1.92, 14):
            start = soma.get_center() + 0.42 * np.array([np.cos(angle), np.sin(angle), 0])
            end = LEFT * 3.75 + UP * 4.75 + 1.05 * np.array([np.cos(angle), np.sin(angle), 0])
            branch = Line(start, end, color=ORANGE, stroke_width=3)
            dendrite_lines.add(branch)

        axon_segments = VGroup()
        for i in range(8):
            x = -1.70 + i * 0.57
            seg = Line(
                RIGHT * x + UP * 4.75,
                RIGHT * (x + 0.38) + UP * 4.75,
                color="#9EA8B8",
                stroke_width=11,
            )
            axon_segments.add(seg)

        myelin = VGroup()
        for i in (0, 1, 4, 5, 6):
            x = -1.70 + i * 0.57
            myelin.add(Line(RIGHT * x + UP * 4.75, RIGHT * (x + 0.38) + UP * 4.75,
                            color=CYAN, stroke_width=14))

        terminal_center = RIGHT * 2.78 + UP * 4.75
        terminals = VGroup()
        for dy in (-0.75, -0.38, 0, 0.38, 0.75):
            end = terminal_center + RIGHT * 0.85 + UP * dy
            terminals.add(Line(terminal_center, end, color=ORANGE, stroke_width=3))
            terminals.add(Dot(end, radius=0.07, color=ORANGE))

        labels = VGroup(
            persian("دندریت‌ها", 0.30, ORANGE),
            persian("دانهٔ سلول", 0.30, WHITE),
            persian("آکسون", 0.30, MUTED),
            persian("غلاف میلین", 0.30, MUTED),
            persian("گره رانویه", 0.30, MUTED),
            persian("پایانهٔ آکسونی", 0.30, MUTED),
        )
        labels[0].move_to(LEFT * 3.08 + UP * 5.62)
        labels[1].move_to(LEFT * 1.48 + UP * 5.15)
        labels[2].move_to(RIGHT * 0.55 + UP * 5.55)
        labels[3].move_to(RIGHT * 0.15 + UP * 3.95)
        labels[4].move_to(RIGHT * 1.65 + UP * 3.95)
        labels[5].move_to(RIGHT * 3.25 + UP * 5.50)

        brain = VGroup(dendrite_lines, soma, axon_segments, myelin, terminals)
        self.play(
            Create(dendrite_lines),
            GrowFromCenter(soma),
            Create(axon_segments),
            Create(myelin),
            Create(terminals),
            *[FadeIn(label) for label in labels],
            run_time=2.0,
        )

        signal_dot = Dot(soma.get_center(), radius=0.09, color="#FFE0A3")
        self.add(signal_dot)
        path_positions = [soma.get_center()]
        path_positions += [LEFT * (1.8 - i * 0.55) + UP * 4.75 for i in range(8)]
        path_positions += [terminal_center]
        for i in range(len(path_positions) - 1):
            self.play(signal_dot.animate.move_to(path_positions[i + 1]), run_time=0.12)

        equation_card = RoundedRectangle(width=8.05, height=2.10, corner_radius=0.12,
                                         fill_color="#101426", fill_opacity=0.92,
                                         stroke_color="#2C3455", stroke_width=2)
        equation_card.move_to(UP * 1.98)
        equation_title = persian("مدل «نشت، ادغام و شلیک»", 0.42, ORANGE)
        equation_title.next_to(equation_card.get_top(), DOWN, buff=0.17)
        equation = Text(
            "τm dV/dt = -(V - Vr) + RI",
            font="DejaVu Sans",
            font_size=38,
            color=WHITE,
        )
        equation.next_to(equation_title, DOWN, buff=0.20)
        params = persian("V ≈ ۵۵ میلی‌ولت  •  آستانه: ۵۵− میلی‌ولت", 0.30, MUTED)
        params.next_to(equation, DOWN, buff=0.16)
        equation_group = VGroup(equation_card, equation_title, equation, params)
        self.play(FadeIn(equation_group, shift=UP * 0.25), run_time=0.8)

        potential = RoundedRectangle(width=8.05, height=2.15, corner_radius=0.12,
                                     fill_color="#101426", fill_opacity=0.92,
                                     stroke_color="#2C3455", stroke_width=2)
        potential.move_to(DOWN * 0.58)
        potential_title = persian("پتانسیل غشاء", 0.38, CYAN)
        potential_title.move_to(potential.get_top() + DOWN * 0.42)
        threshold = DashedLine(potential.get_left() + DOWN * 0.60,
                               potential.get_right() + DOWN * 0.60,
                               color=PINK, dash_length=0.10)
        threshold_label = persian("آستانهٔ ۵۵− میلی‌ولت", 0.24, PINK)
        threshold_label.next_to(threshold, RIGHT, buff=-1.15).shift(UP * 0.10)
        trace = VMobject()
        trace.set_points_smoothly([
            potential.get_left() + UP * 0.12,
            potential.get_left() + RIGHT * 1.8 + DOWN * 0.05,
            potential.get_left() + RIGHT * 3.7 + DOWN * 0.34,
            potential.get_left() + RIGHT * 5.2 + DOWN * 0.05,
            potential.get_right() + UP * 0.35,
        ])
        trace.set_stroke(ORANGE, 5)
        trace_group = VGroup(potential, potential_title, threshold, threshold_label, trace)
        self.play(FadeIn(potential, shift=UP * 0.20), run_time=0.5)
        self.play(Write(potential_title), Create(threshold), FadeIn(threshold_label),
                  Create(trace), run_time=1.2)

        separator = Line(LEFT * 4.0 + DOWN * 2.05, RIGHT * 4.0 + DOWN * 2.05,
                         color="#35405F", stroke_width=2)
        self.play(Create(separator), run_time=0.4)

    def artificial_scene(self):
        title = section_title("نورون مصنوعی", "از ورودی‌ها تا خروجی احتمالی", CYAN)
        title.move_to(UP * 6.95)
        self.play(FadeIn(title, shift=DOWN * 0.20), run_time=0.7)

        input_nodes = VGroup()
        input_labels = VGroup()
        input_values = [(0.85, CYAN), (1.52, PINK), (1.58, CYAN),
                        (0.79, CYAN), (0.21, PINK)]
        for i, (value, color) in enumerate(input_values):
            y = 5.05 - i * 0.82
            node = neuron_dot(LEFT * 3.25 + UP * y, 0.25, color)
            label = persian(f"x{i+1}", 0.30, MUTED)
            label.next_to(node, LEFT, buff=0.12)
            val = persian(f"{value:.2f}".replace("-", "−"), 0.28, WHITE)
            val.next_to(node, RIGHT, buff=0.12)
            input_nodes.add(node)
            input_labels.add(label, val)

        weights = [0.35, -0.60, 0.70, 0.45, -0.50]
        weight_labels = VGroup()
        connection_lines = VGroup()
        sum_center = LEFT * 0.15 + UP * 3.45
        for i, (value, color) in enumerate(input_values):
            y = 5.05 - i * 0.82
            start = input_nodes[i].get_right()
            line = Line(start, sum_center + DOWN * 0.15, color=color,
                        stroke_width=2.5)
            connection_lines.add(line)
            w = persian(f"w{i+1}: {weights[i]:+.2f}".replace("-", "−"),
                        0.25, CYAN if weights[i] > 0 else PINK)
            w.move_to(UP * (y - 0.05) + LEFT * 1.25)
            weight_labels.add(w)

        sum_circle = neuron_dot(sum_center, 0.72, CYAN)
        sum_symbol = persian("Σ", 0.70, WHITE)
        sum_symbol.move_to(sum_center)
        sum_group = VGroup(sum_circle, sum_symbol)

        bias = persian("b = ۰٫۲۰+", 0.30, CYAN)
        bias.move_to(sum_center + UP * 1.15)
        self.play(
            FadeIn(input_nodes),
            FadeIn(input_labels),
            Create(connection_lines),
            FadeIn(weight_labels),
            run_time=1.4,
        )
        self.play(GrowFromCenter(sum_group), FadeIn(bias), run_time=0.8)

        weighted_sum = -2.84
        sum_value = persian("z = −۲٫۸۴", 0.36, WHITE)
        sum_value.next_to(sum_group, DOWN, buff=0.18)
        self.play(FadeIn(sum_value), run_time=0.5)

        sigmoid_label = persian("سیگموید", 0.38, CYAN)
        sigmoid_label.move_to(RIGHT * 2.28 + UP * 4.15)
        sigmoid_symbol = persian("σ(z)", 0.34, WHITE)
        sigmoid_symbol.next_to(sigmoid_label, DOWN, buff=0.12)
        output_card = neuron_dot(RIGHT * 3.55 + UP * 3.45, 0.32, CYAN)
        output_value = persian("۰٫۰۵۵", 0.30, WHITE)
        output_value.move_to(output_card)
        output_label = persian("خروجی", 0.30, MUTED)
        output_label.move_to(RIGHT * 3.55 + UP * 4.20)
        sigmoid_arrow = Arrow(sum_center + RIGHT * 0.85, RIGHT * 2.55 + UP * 3.45,
                              buff=0.20, color=CYAN, stroke_width=4)

        self.play(
            FadeIn(sigmoid_label),
            FadeIn(sigmoid_symbol),
            GrowArrow(sigmoid_arrow),
            GrowFromCenter(output_card),
            FadeIn(output_value),
            FadeIn(output_label),
            run_time=1.2,
        )

        formula_card = RoundedRectangle(width=8.05, height=2.35, corner_radius=0.12,
                                        fill_color="#101426", fill_opacity=0.92,
                                        stroke_color="#2C3455", stroke_width=2)
        formula_card.move_to(DOWN * 0.10)
        formula_title = persian("فعال‌سازی لجستیکی", 0.38, CYAN)
        formula_title.move_to(formula_card.get_top() + DOWN * 0.45)
        formula = Text(
            "z = Σ(wi · xi) + b",
            font="DejaVu Sans",
            font_size=38,
            color=WHITE,
        )
        formula.next_to(formula_title, DOWN, buff=0.20)
        sigmoid_formula = Text(
            "σ(z) = 1 / (1 + e⁻z)",
            font="DejaVu Sans",
            font_size=38,
            color=WHITE,
        )
        sigmoid_formula.next_to(formula, DOWN, buff=0.18)
        self.play(FadeIn(formula_card), FadeIn(formula_title),
                  Write(formula), Write(sigmoid_formula), run_time=1.2)

        axes = Axes(
            x_range=(-6, 6, 2),
            y_range=(-0.1, 1.1, 0.25),
            x_length=7.8,
            y_length=2.65,
            axis_config={"color": "#5D6681", "stroke_width": 2},
            tips=False,
        )
        axes.move_to(DOWN * 3.08)
        curve = axes.plot(lambda z: 1 / (1 + np.exp(-z)),
                          x_range=(-6, 6),
                          color=WHITE,
                          stroke_width=5)
        curve_title = persian("خم فعال‌سازی", 0.34, CYAN)
        curve_title.move_to(DOWN * 2.02 + RIGHT * 2.00)
        marker_z = weighted_sum
        marker_x = axes.c2p(marker_z, 0)
        marker_y = axes.c2p(marker_z, 1 / (1 + np.exp(-marker_z)))
        marker_line = DashedLine(marker_x, marker_y, color=PINK,
                                 dash_length=0.08)
        marker_dot = Dot(marker_y, radius=0.09, color="#FFE0A3")
        curve_value = persian("z = −۲٫۸۴  •  σ(z) = ۰٫۰۵۵", 0.27, MUTED)
        curve_value.move_to(DOWN * 4.48)
        self.play(FadeIn(axes), FadeIn(curve_title), Create(curve),
                  run_time=1.2)
        self.play(Create(marker_line), GrowFromCenter(marker_dot),
                  FadeIn(curve_value), run_time=0.7)

        pulse = Circle(radius=0.18, color="#FFE0A3", stroke_width=3)
        pulse.move_to(output_card)
        for radius in (0.45, 0.70, 0.95):
            ring = Circle(radius=radius, color=CYAN, stroke_width=3)
            ring.move_to(output_card)
            self.play(Create(ring), run_time=0.22)
            self.play(FadeOut(ring), run_time=0.18)
