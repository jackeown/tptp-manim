from manim import *


class MainScene(Scene):
    def construct(self):
        timing = {
            "global_speed": 1.25,
            "semantic_transform": 3.0,
            "intro_title": 0.8,
            "mp_fade": 1.0,
            "mp_indicate": 0.8,
            "mp_move": 0.8,
            "wait_mp": 0.4,
            "cancel_fade": 1.0,
            "rect_create": 0.6,
            "rect_color": 0.6,
            "cancel_move": 0.8,
            "wait_cancel": 0.6,
            "intro_fade_out": 0.8,
            "main_title": 1.0,
            "parent_fade": 1.0,
            "wait_parent": 0.8,
            "mgu_write": 1.0,
            "wait_mgu": 0.8,
            "subst_copy_move": 1.0,
            "wait_subst": 0.8,
            "select_copy_move": 1.0,
            "select_transform": 1.0,
            "wait_select": 0.5,
            "cancel_create": 0.8,
            "cancel_color": 0.7,
            "wait_resolve": 0.5,
            "result_fade": 0.9,
            "resolvent_move": 3.0,
            "wait_result": 1.2,
            "cleanup_fade": 0.8,
            "title_replace": 0.8,
            "wait_result_large": 2.0,
        }
        self.timing = timing
        slow_factor = timing["global_speed"]
        semantic_transform_time = timing["semantic_transform"] * slow_factor

        colors = {
            "select": YELLOW,
            "subst": BLUE,
            "remove": RED,
            "result": GREEN,
        }

        intro_title = Text("Resolution Intuition", font_size=26, color=WHITE)
        intro_title.to_edge(UP, buff=0.35)
        self.play(Write(intro_title), run_time=timing["intro_title"] * slow_factor)

        mp_label = Text("1. Modus Ponens", font_size=22, color=colors["select"])
        mp_label.move_to([-5.3, 1.7, 0])
        mp_implication = MathTex(r"P", r"\rightarrow", r"Q", font_size=40).move_to([-0.7, 1.7, 0])
        mp_fact = MathTex(r"P", font_size=40).move_to([-0.7, 0.85, 0])
        mp_result = mp_implication[2].copy()
        mp_result_target = MathTex(r"Q", font_size=40, color=colors["result"]).move_to([3.1, 1.25, 0])
        self.play(FadeIn(mp_label), Write(mp_implication), FadeIn(mp_fact), run_time=timing["mp_fade"] * slow_factor)
        self.play(
            Indicate(mp_implication[1], color=colors["select"]),
            Indicate(mp_fact, color=colors["select"]),
            run_time=timing["mp_indicate"] * slow_factor,
        )
        self.add(mp_result)
        self.play(
            mp_result.animate.move_to(mp_result_target.get_center()).set_color(colors["result"]),
            run_time=timing["mp_move"] * slow_factor,
            rate_func=smooth,
        )
        self.wait(timing["wait_mp"] * slow_factor)

        cancel_label = Text("2. Cancelling literals", font_size=22, color=colors["remove"])
        cancel_label.move_to([-5.3, -0.35, 0])
        cancel_clause_core = MathTex(r"P", r"\lor", r"Q", font_size=40).move_to([-0.7, -0.35, 0])
        cancel_neg = MathTex(r"\neg", font_size=40).next_to(cancel_clause_core[0], LEFT, buff=0.08)
        cancel_fact = MathTex(r"P", font_size=40).move_to([-0.7, -1.2, 0])
        cancel_result = cancel_clause_core[2].copy()
        cancel_result_target = MathTex(r"Q", font_size=40, color=colors["result"]).move_to([3.1, -0.7, 0])
        cancel_clause_source = mp_implication.copy()
        cancel_fact_source = mp_fact.copy()
        self.add(cancel_clause_source, cancel_fact_source)
        self.play(
            FadeIn(cancel_label),
            TransformMatchingTex(
                cancel_clause_source,
                cancel_clause_core,
                key_map={r"\rightarrow": r"\lor"},
                fade_transform_mismatches=True,
            ),
            FadeIn(cancel_neg),
            cancel_fact_source.animate.move_to(cancel_fact.get_center()),
            run_time=timing["cancel_fade"] * slow_factor,
            rate_func=smooth,
        )
        cancel_fact = cancel_fact_source
        cancel_rect_clause = SurroundingRectangle(VGroup(cancel_neg, cancel_clause_core[0]), color=colors["remove"], buff=0.08)
        cancel_rect_fact = SurroundingRectangle(cancel_fact, color=colors["remove"], buff=0.08)
        self.play(Create(cancel_rect_clause), Create(cancel_rect_fact), run_time=timing["rect_create"] * slow_factor)
        self.play(
            VGroup(cancel_neg, cancel_clause_core[0]).animate.set_color(colors["remove"]),
            cancel_fact.animate.set_color(colors["remove"]),
            run_time=timing["rect_color"] * slow_factor,
        )
        self.add(cancel_result)
        self.play(
            cancel_result.animate.move_to(cancel_result_target.get_center()).set_color(colors["result"]),
            run_time=timing["cancel_move"] * slow_factor,
            rate_func=smooth,
        )
        self.wait(timing["wait_cancel"] * slow_factor)

        multi_label = Text("3. Many literals", font_size=22, color=colors["remove"])
        multi_label.move_to([-5.3, -2.4, 0])
        multi_1 = MathTex(r"\neg", r"p", r"\lor", r"q", r"\lor", r"r", font_size=40).move_to([-0.7, -2.4, 0])
        multi_2 = MathTex(r"p", r"\lor", r"s", r"\lor", r"\neg", r"t", font_size=40).move_to([-0.7, -3.2, 0])

        multi_result_parts = [r"q", r"\lor", r"r", r"\lor", r"s", r"\lor", r"\neg", r"t"]
        multi_result_target = MathTex(*multi_result_parts, font_size=40, color=colors["result"]).move_to([3.1, -2.8, 0])

        self.play(FadeIn(multi_label), Write(multi_1), Write(multi_2), run_time=timing["mp_fade"] * slow_factor)

        multi_rect_1 = SurroundingRectangle(multi_1[:2], color=colors["remove"], buff=0.08)
        multi_rect_2 = SurroundingRectangle(multi_2[0], color=colors["remove"], buff=0.08)

        self.play(Create(multi_rect_1), Create(multi_rect_2), run_time=timing["rect_create"] * slow_factor)
        self.play(
            multi_1[:2].animate.set_color(colors["remove"]),
            multi_2[0].animate.set_color(colors["remove"]),
            run_time=timing["rect_color"] * slow_factor,
        )

        # We'll copy the remaining parts to the result
        multi_rem_1 = multi_1[3:6].copy()
        multi_rem_2 = multi_2[2:6].copy()

        self.add(multi_rem_1, multi_rem_2)
        self.play(
            multi_rem_1.animate.move_to(multi_result_target[:3].get_center()).set_color(colors["result"]),
            multi_rem_2.animate.move_to(multi_result_target[4:].get_center()).set_color(colors["result"]),
            FadeIn(multi_result_target[3]), # The middle OR
            run_time=timing["cancel_move"] * slow_factor,
            rate_func=smooth,
        )
        self.wait(timing["wait_cancel"] * slow_factor)

        self.play(
            FadeOut(VGroup(
                intro_title, mp_label, mp_implication, mp_fact, mp_result,
                cancel_label, cancel_clause_core, cancel_neg, cancel_fact, cancel_result, cancel_rect_clause, cancel_rect_fact,
                multi_label, multi_1, multi_2, multi_rem_1, multi_rem_2, multi_result_target[3], multi_rect_1, multi_rect_2
            )),
            run_time=timing["intro_fade_out"] * slow_factor,
        )

        title = Title(r"First-Order Resolution - Example", font_size=38)
        self.play(Write(title), run_time=timing["main_title"] * slow_factor)

        left_x = -5.8
        formula_x = -1.4

        def label(text, y, color=WHITE):
            item = Text(text, font_size=22, color=color)
            item.move_to([left_x + item.width / 2, y, 0])
            return item

        def formula(parts, y, changed=(), color=WHITE, font_size=34, max_width=6.0):
            item = MathTex(*parts, font_size=font_size)
            for idx, part in enumerate(item):
                part.set_color(color if idx in changed else WHITE)
            if item.width > max_width:
                item.scale_to_fit_width(max_width)
            item.move_to([formula_x + item.width / 2, y, 0])
            return item

        parent_1_parts = [
            r"P(",
            r"x",
            r")",
            r"\lor",
            r"Q(",
            r"x",
            r")",
        ]
        parent_2_parts = [
            r"\neg",
            r"P(",
            r"f(a)",
            r")",
            r"\lor",
            r"R(a)",
        ]

        parent_1_label = label("Parent 1", 1.55)
        parent_2_label = label("Parent 2", 0.75)
        parent_1 = formula(parent_1_parts, 1.55)
        parent_2 = formula(parent_2_parts, 0.75)

        self.play(
            FadeIn(parent_1_label),
            FadeIn(parent_2_label),
            Write(parent_1),
            Write(parent_2),
            run_time=timing["parent_fade"] * slow_factor,
        )
        self.wait(timing["wait_parent"] * slow_factor)

        mgu_label = Text("Most General Unifier (MGU)", font_size=20, color=colors["subst"])
        mgu = MathTex(r"\sigma", r"=", r"x", r"\mapsto", r"f(a)", font_size=32)
        mgu_group = VGroup(mgu_label, mgu).arrange(DOWN, buff=0.15).to_edge(RIGHT, buff=0.65).shift(UP * 0.2)
        mgu[2].set_color(colors["subst"])
        mgu[4].set_color(colors["subst"])
        self.play(Write(mgu_group), run_time=timing["mgu_write"] * slow_factor)
        self.wait(timing["wait_mgu"] * slow_factor)

        substituted_1_parts = [
            r"P(",
            r"f(a)",
            r")",
            r"\lor",
            r"Q(",
            r"f(a)",
            r")",
        ]
        substituted_2_parts = parent_2_parts
        subst_label = label("Step 1: Unify using MGU", -0.15, colors["subst"])
        substituted_1 = formula(
            substituted_1_parts,
            -0.15,
            changed=[1, 5],
            color=colors["subst"],
        )
        substituted_2 = formula(substituted_2_parts, -0.95, changed=(), color=colors["subst"])

        subst_1_copy = parent_1.copy()
        subst_2_copy = parent_2.copy()
        self.add(subst_1_copy, subst_2_copy)
        self.play(
            FadeIn(subst_label),
            subst_1_copy.animate.move_to(substituted_1.get_center()),
            subst_2_copy.animate.move_to(substituted_2.get_center()),
            run_time=timing["subst_copy_move"] * slow_factor,
            rate_func=smooth,
        )
        self.play(
            TransformMatchingTex(
                subst_1_copy,
                substituted_1,
                key_map={r"x": r"f(a)"},
                fade_transform_mismatches=True,
            ),
            TransformMatchingTex(
                subst_2_copy,
                substituted_2,
                fade_transform_mismatches=True,
            ),
            run_time=semantic_transform_time,
            rate_func=smooth,
        )
        self.wait(timing["wait_subst"] * slow_factor)

        select_label = label("Step 2: Resolve Literals", -1.95, colors["select"])
        selected_1 = formula(substituted_1_parts, -1.95, changed=[0, 1, 2], color=colors["select"])
        selected_2 = formula(substituted_2_parts, -2.75, changed=[0, 1, 2, 3], color=colors["select"])

        selected_1_copy = substituted_1.copy()
        selected_2_copy = substituted_2.copy()
        self.add(selected_1_copy, selected_2_copy)
        self.play(
            FadeIn(select_label),
            selected_1_copy.animate.move_to(selected_1.get_center()),
            selected_2_copy.animate.move_to(selected_2.get_center()),
            run_time=timing["select_copy_move"] * slow_factor,
            rate_func=smooth,
        )
        self.play(
            TransformMatchingTex(selected_1_copy, selected_1, fade_transform_mismatches=True),
            TransformMatchingTex(selected_2_copy, selected_2, fade_transform_mismatches=True),
            run_time=timing["select_transform"] * slow_factor,
            rate_func=smooth,
        )
        self.wait(timing["wait_select"] * slow_factor)

        cancel_1 = SurroundingRectangle(VGroup(selected_1[0], selected_1[1], selected_1[2]), color=colors["remove"], buff=0.08)
        cancel_2 = SurroundingRectangle(VGroup(selected_2[0], selected_2[1], selected_2[2], selected_2[3]), color=colors["remove"], buff=0.08)
        self.play(Create(cancel_1), Create(cancel_2), run_time=timing["cancel_create"] * slow_factor)
        self.play(
            VGroup(selected_1[0], selected_1[1], selected_1[2]).animate.set_color(colors["remove"]),
            VGroup(selected_2[0], selected_2[1], selected_2[2], selected_2[3]).animate.set_color(colors["remove"]),
            run_time=timing["cancel_color"] * slow_factor,
        )
        self.wait(timing["wait_resolve"] * slow_factor)

        resolvent_parts = [
            r"Q(",
            r"f(a)",
            r")",
            r"\lor",
            r"R(a)",
        ]
        result_label = label("Resolvent", -3.65, colors["result"])
        resolvent = formula(resolvent_parts, -3.65, color=colors["result"], changed=range(len(resolvent_parts)))

        remaining_1 = VGroup(selected_1[4], selected_1[5], selected_1[6]).copy()
        remaining_2 = selected_2[5].copy()
        self.add(remaining_1, remaining_2)
        self.play(
            FadeOut(cancel_1),
            FadeOut(cancel_2),
            FadeOut(VGroup(selected_1[0], selected_1[1], selected_1[2], selected_1[3])),
            FadeOut(VGroup(selected_2[0], selected_2[1], selected_2[2], selected_2[3], selected_2[4])),
            FadeIn(result_label),
            run_time=timing["result_fade"] * slow_factor,
        )
        self.play(
            remaining_1.animate.move_to(VGroup(resolvent[0], resolvent[1], resolvent[2]).get_center()).set_color(colors["result"]),
            remaining_2.animate.move_to(resolvent[4].get_center()).set_color(colors["result"]),
            FadeIn(resolvent[3]),
            run_time=semantic_transform_time,
            rate_func=smooth,
        )
        self.wait(timing["wait_result"] * slow_factor)

        self.play(
            FadeOut(
                VGroup(
                    parent_1_label,
                    parent_2_label,
                    parent_1,
                    parent_2,
                    mgu_group,
                    subst_label,
                    substituted_1,
                    substituted_2,
                    select_label,
                    VGroup(selected_1[4], selected_1[5], selected_1[6]),
                    selected_2[5],
                    result_label,
                    remaining_1,
                    remaining_2,
                    resolvent[3],
                )
            ),
            run_time=timing["cleanup_fade"] * slow_factor,
        )

        next_title = Title(r"First-Order Resolution - More Involved Example", font_size=36)
        self.play(ReplacementTransform(title, next_title), run_time=timing["title_replace"] * slow_factor)
        title = next_title

        parent_3_parts = [
            r"P(",
            r"x",
            r",",
            r"g(y)",
            r")",
            r"\lor",
            r"S(",
            r"x",
            r",",
            r"y",
            r")",
            r"\lor",
            r"U(",
            r"y",
            r")",
        ]
        parent_4_parts = [
            r"\neg",
            r"P(",
            r"a",
            r",",
            r"z",
            r")",
            r"\lor",
            r"T(",
            r"z",
            r")",
        ]

        parent_3_label = label("Parent 1", 1.35)
        parent_4_label = label("Parent 2", 0.55)
        parent_3 = formula(parent_3_parts, 1.35, font_size=29, max_width=6.7)
        parent_4 = formula(parent_4_parts, 0.55, font_size=31, max_width=6.4)

        self.play(
            FadeIn(parent_3_label),
            FadeIn(parent_4_label),
            Write(parent_3),
            Write(parent_4),
            run_time=timing["parent_fade"] * slow_factor,
        )
        self.wait(timing["wait_parent"] * slow_factor)

        mgu_2_label = Text("Most General Unifier (MGU)", font_size=20, color=colors["subst"])
        mgu_2 = MathTex(
            r"\sigma",
            r":",
            r"x",
            r"\mapsto",
            r"a",
            r",",
            r"z",
            r"\mapsto",
            r"g(y)",
            font_size=30,
        )
        mgu_2_group = VGroup(mgu_2_label, mgu_2).arrange(DOWN, buff=0.15).to_edge(RIGHT, buff=0.5).shift(UP * 0.2)
        for idx in [2, 4, 6, 8]:
            mgu_2[idx].set_color(colors["subst"])
        self.play(Write(mgu_2_group), run_time=timing["mgu_write"] * slow_factor)
        self.wait(timing["wait_mgu"] * slow_factor)

        substituted_3_parts = [
            r"P(",
            r"a",
            r",",
            r"g(y)",
            r")",
            r"\lor",
            r"S(",
            r"a",
            r",",
            r"y",
            r")",
            r"\lor",
            r"U(",
            r"y",
            r")",
        ]
        substituted_4_parts = [
            r"\neg",
            r"P(",
            r"a",
            r",",
            r"g(y)",
            r")",
            r"\lor",
            r"T(",
            r"g(y)",
            r")",
        ]
        subst_2_label = label("Step 1: Unify using MGU", -0.25, colors["subst"])
        substituted_3 = formula(
            substituted_3_parts,
            -0.25,
            changed=[1, 7],
            color=colors["subst"],
            font_size=29,
            max_width=6.7,
        )
        substituted_4 = formula(
            substituted_4_parts,
            -1.05,
            changed=[4, 8],
            color=colors["subst"],
            font_size=31,
            max_width=6.4,
        )

        subst_3_copy = parent_3.copy()
        subst_4_copy = parent_4.copy()
        self.add(subst_3_copy, subst_4_copy)
        self.play(
            FadeIn(subst_2_label),
            subst_3_copy.animate.move_to(substituted_3.get_center()),
            subst_4_copy.animate.move_to(substituted_4.get_center()),
            run_time=timing["subst_copy_move"] * slow_factor,
            rate_func=smooth,
        )
        self.play(
            TransformMatchingTex(
                subst_3_copy,
                substituted_3,
                key_map={r"x": r"a"},
                fade_transform_mismatches=True,
            ),
            TransformMatchingTex(
                subst_4_copy,
                substituted_4,
                key_map={r"z": r"g(y)"},
                fade_transform_mismatches=True,
            ),
            run_time=semantic_transform_time,
            rate_func=smooth,
        )
        self.wait(timing["wait_subst"] * slow_factor)

        select_2_label = label("Step 2: Resolve Literals", -2.05, colors["select"])
        selected_3 = formula(
            substituted_3_parts,
            -2.05,
            changed=[0, 1, 2, 3, 4],
            color=colors["select"],
            font_size=29,
            max_width=6.7,
        )
        selected_4 = formula(
            substituted_4_parts,
            -2.85,
            changed=[0, 1, 2, 3, 4, 5],
            color=colors["select"],
            font_size=31,
            max_width=6.4,
        )

        selected_3_copy = substituted_3.copy()
        selected_4_copy = substituted_4.copy()
        self.add(selected_3_copy, selected_4_copy)
        self.play(
            FadeIn(select_2_label),
            selected_3_copy.animate.move_to(selected_3.get_center()),
            selected_4_copy.animate.move_to(selected_4.get_center()),
            run_time=timing["select_copy_move"] * slow_factor,
            rate_func=smooth,
        )
        self.play(
            TransformMatchingTex(selected_3_copy, selected_3, fade_transform_mismatches=True),
            TransformMatchingTex(selected_4_copy, selected_4, fade_transform_mismatches=True),
            run_time=timing["select_transform"] * slow_factor,
            rate_func=smooth,
        )

        cancel_3 = SurroundingRectangle(VGroup(selected_3[0], selected_3[1], selected_3[2], selected_3[3], selected_3[4]), color=colors["remove"], buff=0.08)
        cancel_4 = SurroundingRectangle(VGroup(selected_4[0], selected_4[1], selected_4[2], selected_4[3], selected_4[4], selected_4[5]), color=colors["remove"], buff=0.08)
        self.play(Create(cancel_3), Create(cancel_4), run_time=timing["cancel_create"] * slow_factor)
        self.play(
            VGroup(selected_3[0], selected_3[1], selected_3[2], selected_3[3], selected_3[4]).animate.set_color(colors["remove"]),
            VGroup(selected_4[0], selected_4[1], selected_4[2], selected_4[3], selected_4[4], selected_4[5]).animate.set_color(colors["remove"]),
            run_time=timing["cancel_color"] * slow_factor,
        )

        resolvent_2_parts = [
            r"S(",
            r"a",
            r",",
            r"y",
            r")",
            r"\lor",
            r"U(",
            r"y",
            r")",
            r"\lor",
            r"T(",
            r"g(y)",
            r")",
        ]
        result_2_label = label("Resolvent", -3.65, colors["result"])
        resolvent_2 = formula(resolvent_2_parts, -3.65, color=colors["result"], changed=range(len(resolvent_2_parts)), font_size=29, max_width=6.7)

        remaining_3 = VGroup(selected_3[6], selected_3[7], selected_3[8], selected_3[9], selected_3[10], selected_3[11], selected_3[12], selected_3[13], selected_3[14]).copy()
        remaining_4 = VGroup(selected_4[7], selected_4[8], selected_4[9]).copy()
        self.add(remaining_3, remaining_4)
        self.play(
            FadeOut(cancel_3),
            FadeOut(cancel_4),
            FadeOut(VGroup(selected_3[0], selected_3[1], selected_3[2], selected_3[3], selected_3[4], selected_3[5])),
            FadeOut(VGroup(selected_4[0], selected_4[1], selected_4[2], selected_4[3], selected_4[4], selected_4[5], selected_4[6])),
            FadeIn(result_2_label),
            run_time=timing["result_fade"] * slow_factor,
        )
        self.play(
            remaining_3.animate.move_to(VGroup(resolvent_2[0], resolvent_2[1], resolvent_2[2], resolvent_2[3], resolvent_2[4], resolvent_2[5], resolvent_2[6], resolvent_2[7], resolvent_2[8]).get_center()).set_color(colors["result"]),
            remaining_4.animate.move_to(VGroup(resolvent_2[10], resolvent_2[11], resolvent_2[12]).get_center()).set_color(colors["result"]),
            FadeIn(resolvent_2[9]),
            run_time=semantic_transform_time,
            rate_func=smooth,
        )
        self.wait(timing["wait_result_large"] * slow_factor)
