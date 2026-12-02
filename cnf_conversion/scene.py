from manim import *

class MainScene(Scene):
    def construct(self):
        # Timing parameters
        timing = {
            "global_speed": 1.25,
            "title_write": 1.0,
            "fade_label": 0.5,
            "first_row_write": 1.0,
            "slide_formula": 0.7,
            "semantic_transform": 2.5,
            "solid_slide": 0.7,
            "color_update": 0.5,
            "color_final": 0.5,
            "wait_step": 0.1,
            "wait_loop": 0.5,
            "wait_final": 1.5,
            "clear_wait": 1.0,
        }
        self.timing = timing
        self.slow_factor = timing["global_speed"]

        # 1. Mini-examples for each step
        mini_examples = [
            {
                "title": "Step 1: Eliminate Implication",
                "steps": [
                    {"parts": [r"p", r"\rightarrow", r"q"], "desc": "Initial", "color": WHITE, "changed": []},
                    {"parts": [r"\neg", r"p", r"\lor", r"q"], "desc": "Result", "color": RED, "changed": [0, 2]}
                ]
            },
            {
                "title": "Step 2: Move Negations In (De Morgan's Laws)",
                "steps": [
                    {"parts": [r"\neg", r"(", r"p", r"\lor", r"q", r")", r"\land", r"\neg", r"(", r"r", r"\land", r"s", r")"], "desc": "Initial", "color": WHITE, "changed": []},
                    {"parts": [r"(", r"\neg", r"p", r"\land", r"\neg", r"q", r")", r"\land", r"(", r"\neg", r"r", r"\lor", r"\neg", r"s", r")"], "desc": "Result", "color": BLUE, "changed": [1, 2, 3, 4, 5, 8, 9, 10, 11, 12]}
                ]
            },
            {
                "title": "Step 2: Move Negations In (Quantifiers)",
                "steps": [
                    {"parts": [r"\neg", r"\forall x", r"P(x)"], "desc": "Initial", "color": WHITE, "changed": []},
                    {"parts": [r"\exists x", r"\neg", r"P(x)"], "desc": "Result", "color": BLUE, "changed": [0, 1]}
                ]
            },
            {
                "title": "Step 2: Move Negations In (Overall)",
                "steps": [
                    {"parts": [r"\neg", r"(", r"\forall x", r"P(x)", r"\lor", r"\exists y", r"Q(y)", r")"], "desc": "Initial", "color": WHITE, "changed": []},
                    {"parts": [r"\exists x", r"\neg", r"P(x)", r"\land", r"\forall y", r"\neg", r"Q(y)"], "desc": "Result", "color": BLUE, "changed": [0, 1, 2, 3, 4, 5, 6]}
                ]
            },
            {
                "title": "Step 3: Move Quantifiers Out",
                "steps": [
                    {"parts": [r"\forall x", r"P(x)", r"\lor", r"\exists y", r"Q(y)"], "desc": "Initial", "color": WHITE, "changed": []},
                    {"parts": [r"\forall x", r"\exists y", r"(", r"P(x)", r"\lor", r"Q(y)", r")"], "desc": "Result", "color": GREEN, "changed": [1, 2, 6]}
                ]
            },
            {
                "title": "Step 4: Distribute Disjunctions",
                "steps": [
                    {"parts": [r"p", r"\lor", r"(", r"q", r"\land", r"r", r")"], "desc": "Initial", "color": WHITE, "changed": []},
                    {"parts": [r"(", r"p", r"\lor", r"q", r")", r"\land", r"(", r"p", r"\lor", r"r", r")"], "desc": "Result", "color": ORANGE, "changed": [0, 1, 3, 4, 5, 7, 8, 9, 10]}
                ]
            },
            {
                "title": "Step 5: Skolemize (Constants)",
                "steps": [
                    {"parts": [r"\exists x", r"\forall y", r"P(", r"x", r", y)"], "desc": "Treating x", "color": WHITE, "changed": []},
                    {"parts": [r"\forall y", r"P(", r"\mathrm{sk}_1", r", y)"], "desc": "Result", "color": PURPLE, "changed": [2]}
                ]
            },
            {
                "title": "Step 5: Skolemize (Functions)",
                "steps": [
                    {"parts": [r"\forall y", r"\exists z", r"Q(y, ", r"z", r")"], "desc": "Treating z", "color": WHITE, "changed": []},
                    {"parts": [r"\forall y", r"Q(y, ", r"\mathrm{sk}_2(y)", r")"], "desc": "Result", "color": PURPLE, "changed": [2]}
                ]
            }
        ]

        for example in mini_examples:
            self.show_mini_example(example)
            self.play(FadeOut(*self.mobjects))
            self.wait(timing["clear_wait"] * self.slow_factor)

        # 2. Full animation
        full_steps = [
            {
                "parts": [r"\forall x", r"(", r"P(x)", r"\rightarrow", r"\exists y", r"Q(x, y)", r")", r"\rightarrow", r"R"],
                "desc": "Initial",
                "color": WHITE,
                "changed": []
            },
            {
                "parts": [r"\neg", r"\forall x", r"(", r"\neg", r"P(x)", r"\lor", r"\exists y", r"Q(x, y)", r")", r"\lor", r"R"],
                "desc": "Eliminate Implication",
                "color": RED,
                "changed": [0, 3, 5, 9]
            },
            {
                "parts": [r"\exists x", r"(", r"P(x)", r"\land", r"\forall y", r"\neg", r"Q(x, y)", r")", r"\lor", r"R"],
                "desc": "Move Negations In",
                "color": BLUE,
                "changed": [0, 3, 4, 5]
            },
            {
                "parts": [r"\exists x", r"\forall y", r"(", r"P(x)", r"\land", r"\neg", r"Q(x, y)", r"\lor", r"R", r")"],
                "desc": "Move Quantifiers Out",
                "color": GREEN,
                "changed": [0, 1, 2, 8, 9]
            },
            {
                "parts": [r"\exists x", r"\forall y", r"(", r"(", r"P(", r"x", r")", r"\lor", r"R", r")", r"\land", r"(", r"\neg", r"Q(", r"x", r", y)", r"\lor", r"R", r")", r")"],
                "desc": "Distribute Disjunctions",
                "color": ORANGE,
                "changed": [7, 8, 9, 10, 11, 16, 17, 18, 19]
            },
            {
                "parts": [r"\forall y", r"(", r"(", r"P(", r"\mathrm{sk}", r")", r"\lor", r"R", r")", r"\land", r"(", r"\neg", r"Q(", r"\mathrm{sk}", r", y)", r"\lor", r"R", r")", r")"],
                "desc": "Skolemize",
                "color": PURPLE,
                "changed": [4, 13]
            },
            {
                "parts": [r"\{", r"P(", r"\mathrm{sk}", r")", r"\lor", r"R", r",", r"\neg", r"Q(", r"\mathrm{sk}", r", y)", r"\lor", r"R", r"\}"],
                "desc": "Final Clauses",
                "color": YELLOW,
                "changed": [0, 4, 6, 7, 11, 13]
            }
        ]

        full_title = Title(r"Full CNF Conversion Sequence", font_size=40)
        self.play(Write(full_title), run_time=timing["title_write"] * self.slow_factor)
        self.wait(timing["wait_step"] * self.slow_factor)
        self.animate_steps(full_steps, is_mini=False)
        self.wait(timing["wait_final"] * self.slow_factor)

    def show_mini_example(self, example):
        title = Title(example["title"], font_size=40)
        self.play(Write(title), run_time=self.timing["title_write"] * self.slow_factor)
        self.wait(self.timing["wait_step"] * self.slow_factor)
        self.animate_steps(example["steps"], is_mini=True)
        self.wait(self.timing["wait_final"] * self.slow_factor)

    def animate_steps(self, steps, is_mini=False):
        timing = self.timing
        slow_factor = self.slow_factor

        label_x = -6.25 if not is_mini else -4.0
        formula_x = -1.85 if not is_mini else 0.0
        max_formula_width = 3.85 if not is_mini else 7.0
        right_column_buff = 0.15
        start_y = 1.8
        dy = -0.75 if not is_mini else -1.5

        last_formula = None
        last_color = WHITE

        for i, step in enumerate(steps):
            y = start_y + i * dy
            new_color = step["color"]
            desc = step["desc"]
            parts = step["parts"]
            changed_indices = step["changed"]

            label = Text(desc, font_size=20 if not is_mini else 24, color=new_color)
            if is_mini:
                label.move_to([label_x, y, 0])
            else:
                label.move_to([label_x + label.width/2, y, 0])

            target_formula = MathTex(*parts, font_size=28 if not is_mini else 44)
            for idx in range(len(target_formula)):
                if idx in changed_indices:
                    target_formula[idx].set_color(new_color)
                else:
                    target_formula[idx].set_color(last_color)

            if target_formula.width > max_formula_width:
                target_formula.scale_to_fit_width(max_formula_width)

            if is_mini:
                target_formula.move_to([formula_x, y, 0])
            else:
                target_formula.move_to([formula_x + target_formula.width/2, y, 0])

            self.play(FadeIn(label), run_time=timing["fade_label"] * slow_factor)

            if last_formula:
                moving_copy = last_formula.copy()
                self.add(moving_copy)
                self.play(moving_copy.animate.move_to(target_formula.get_center()), run_time=timing["slide_formula"] * slow_factor)

                self.play(
                    TransformMatchingTex(
                        moving_copy,
                        target_formula,
                        fade_transform_mismatches=True,
                        key_map={
                            r"\forall x": r"\exists x",
                            r"\exists x": r"\forall x",
                            r"\forall y": r"\exists y",
                            r"\exists y": r"\forall y",
                            r"\exists z": r"\forall z",
                            r"\lor": r"\land",
                            r"\land": r"\lor",
                            r"\rightarrow": r"\lor",
                            r"x": r"\mathrm{sk}_1",
                            r"z": r"\mathrm{sk}_2(y)",
                            r"P(x)": r"P(\mathrm{sk})",
                        },
                    ),
                    run_time=timing["semantic_transform"] * slow_factor,
                )

                if i == len(steps) - 1:
                    self.play(target_formula.animate.set_color(new_color), run_time=timing["color_final"] * slow_factor)
                    last_formula = target_formula
                    last_color = new_color
                    continue

                if not is_mini:
                    solid_formula = target_formula.copy()
                    solid_formula.to_edge(RIGHT, buff=right_column_buff)
                    solid_formula.set_y(target_formula.get_y())
                    solid_formula.move_to(target_formula.get_center())
                    self.add(solid_formula)
                    self.play(
                        solid_formula.animate.to_edge(RIGHT, buff=right_column_buff).set_y(target_formula.get_y()),
                        run_time=timing["solid_slide"] * slow_factor,
                    )
                    self.play(solid_formula.animate.set_color(new_color), run_time=timing["color_update"] * slow_factor)
                    last_formula = solid_formula
                else:
                    last_formula = target_formula
            else:
                self.play(Write(target_formula), run_time=timing["first_row_write"] * slow_factor)
                last_formula = target_formula

            last_color = new_color
            self.wait(timing["wait_loop"] * slow_factor)
