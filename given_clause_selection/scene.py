from manim import *
import numpy as np

class MainScene(Scene):
    def construct(self):
        self.camera.background_color = BLACK

        # 1. Show Intro (Axioms, CNF, etc.)
        self.show_intro()

        # 2. Setup Main Animation Parameters
        timing = {
            "global_speed": 1.15,
            "repeat_speed": 2.5,
            "title": 0.9,
            "invariant": 0.8,
            "step_1": 0.9,
            "step_2": 0.7,
            "step_3": 0.8,
            "summary": 5.2,
            "set_create": 1.0,
            "initial_nodes": 1.2,
            "reset_nodes": 0.35,
            "mark_given": 0.3,
            "select_arrow": 0.45,
            "move_given": 0.9,
            "fade_select_arrow": 0.25,
            "parent_inference_arrows": 0.58,
            "outgoing_inference_arrow": 0.27,
            "inference_node": 0.28,
            "fade_inference_arrow": 0.32,
            "subsumption": 0.65,
            "after_title": 0.5,
            "after_sets": 0.4,
            "after_nodes": 0.4,
            "after_invariant": 3.2,
            "after_step_1": 2.6,
            "after_step_2": 2.6,
            "after_step_3": 2.6,
            "after_iteration": 0.5,
            "after_subsumption": 2.0,
            "final_wait": 2.0,
        }
        slow_factor = timing["global_speed"]
        self.timing = timing
        fg = WHITE
        processed_fill = "#111820"
        unprocessed_fill = "#111820"
        blue = "#CFE2F3"
        green = "#6AA84F"
        orange = "#E69138"
        purple = "#7564B8"
        arrow_opacity = 0.6
        red = "#E06666"

        def tex_text(content, font_size=20, color=fg):
            return Tex(content, font_size=font_size, color=color)

        # Draw the Sets
        title = Title("Given Clause Selection", font_size=38, color=fg)
        self.play(Write(title), run_time=timing["title"] * slow_factor)
        self.wait(timing["after_title"] * slow_factor)

        processed = Circle(radius=1.5, color=fg, fill_color=processed_fill, fill_opacity=0.72)
        processed.move_to(LEFT * 4.45 + DOWN * 0.65)
        unprocessed = Circle(radius=2.7, color=fg, fill_color=unprocessed_fill, fill_opacity=0.72)
        unprocessed.move_to(RIGHT * 2.95 + DOWN * 0.15)

        p_label = VGroup(
            tex_text(r"Processed Set,", font_size=30),
            MathTex(r"\mathbf{P}", font_size=30, color=fg),
        ).arrange(RIGHT, buff=0.12).move_to(processed.get_center() + DOWN * 0.62)
        u_label = VGroup(
            tex_text(r"Unprocessed Set,", font_size=32),
            MathTex(r"\mathbf{U}", font_size=31, color=fg),
        ).arrange(RIGHT, buff=0.12).move_to(unprocessed.get_center() + DOWN * 0.15)

        self.play(
            Create(processed),
            Create(unprocessed),
            FadeIn(p_label),
            FadeIn(u_label),
            run_time=timing["set_create"] * slow_factor,
        )
        self.wait(timing["after_sets"] * slow_factor)

        # Coordinate Logic for nodes
        def dot(x, y, color, radius=0.13):
            return Circle(radius=radius, color=fg, stroke_width=1.5, fill_color=color, fill_opacity=1).move_to([x, y, 0])

        def safe_points(circle, count, blocked_mobjects, candidates, min_dist=0.48, margin=0.22):
            center = circle.get_center()
            radius = circle.radius
            selected = []
            def inside(candidate): return sum((candidate[:2] - center[:2]) ** 2) ** 0.5 <= radius - margin
            def clear_of_labels(candidate):
                x, y = candidate[:2]
                for mob in blocked_mobjects:
                    if (mob.get_left()[0] - margin <= x <= mob.get_right()[0] + margin
                        and mob.get_bottom()[1] - margin <= y <= mob.get_top()[1] + margin): return False
                return True
            def clear_of_points(candidate): return all(sum((candidate[:2] - point[:2]) ** 2) ** 0.5 >= min_dist for point in selected)
            for x_offset, y_offset in candidates:
                point = center + RIGHT * x_offset + UP * y_offset
                if inside(point) and clear_of_labels(point) and clear_of_points(point): selected.append(point)
                if len(selected) == count: return selected
            return selected

        processed_points = safe_points(processed, 8, [p_label], [
            (-0.85, 0.72), (-1.05, 0.32), (0.52, 0.36), (0.18, -0.38), (0.86, 0.02),
            (-0.98, -0.46), (0.88, -0.54), (-0.18, 0.86), (0.75, 0.82), (-0.58, -0.78),
            (-1.04, -0.48), (0.22, -0.82), (-0.52, 1.0), (1.08, 0.42), (0.0, 1.1),
            (-1.1, -0.8), (1.1, -0.8), (0.8, 0.8)
        ], min_dist=0.34, margin=0.14)

        unprocessed_points = safe_points(unprocessed, 25, [u_label], [
            (-1.45, 1.18), (-0.25, 1.62), (0.58, 1.22), (1.28, 1.2), (1.62, -0.2),
            (-1.6, -1.42), (-0.95, -1.62), (-0.3, -1.35), (0.7, -1.48), (1.18, -1.78),
            (-1.85, -0.72), (-0.95, -0.95), (0.18, 0.92), (1.82, 0.52), (-1.98, 0.28), (0.3, -1.82),
            (1.72, -1.0), (0.98, -0.92), (-0.48, -0.72), (2.0, 0.1), (-1.2, 0.4), (0.5, -0.5),
            (1.0, 0.8), (-0.5, 1.3), (0.2, -1.4)
        ])

        # INITIAL STATE: Only Unprocessed has nodes
        u_initial_nodes = [dot(*pt[:2], blue) for pt in unprocessed_points[:8]]
        self.play(
            LaggedStart(*[FadeIn(n, scale=0.75) for n in u_initial_nodes], lag_ratio=0.1),
            run_time=timing["initial_nodes"] * slow_factor
        )
        self.wait(0.5)

        msg1 = tex_text(r"The input clauses all start off in the unprocessed set...", font_size=28)
        msg1.set_width(min(msg1.width, config.frame_width * 0.45))
        msg1.to_edge(UP, buff=1.3).set_x(-3.2)
        self.play(Write(msg1))
        self.wait(2.0)

        msg2 = tex_text(r"...but because the first few iterations are boring,", font_size=28)
        msg2.set_width(min(msg2.width, config.frame_width * 0.45))
        msg2.move_to(msg1.get_center())

        msg2b = tex_text(r"let's consider being somewhere in the middle of proof search", font_size=28)
        msg2b.set_width(min(msg2b.width, config.frame_width * 0.45))
        msg2b.next_to(msg2, DOWN)
        msg_group = VGroup(msg2, msg2b)

        self.play(ReplacementTransform(msg1, msg2), FadeIn(msg2b))
        self.wait(2.0)

        # FADE IN PROCESSED NODES
        p_nodes = [dot(*processed_points[i][:2], blue) for i in range(4)]
        self.play(
            LaggedStart(*[FadeIn(n, scale=0.75) for n in p_nodes], lag_ratio=0.1),
            FadeOut(msg_group)
        )
        self.wait(1.0)

        # RESUME ANIMATION
        u_blue = [u_initial_nodes[i] for i in [1, 2, 3, 4]]
        u_given = u_initial_nodes[0]
        visible_nodes = [*p_nodes, *u_blue, u_given]

        invariant = VGroup(
            tex_text(r"Every possible inference from", font_size=27),
            VGroup(tex_text(r"the clauses in", font_size=27), MathTex(r"\mathbf{P}", font_size=25, color=fg), tex_text(r"are either", font_size=27)).arrange(RIGHT, buff=0.1),
            VGroup(tex_text(r"already in", font_size=27), MathTex(r"\mathbf{P}", font_size=25, color=fg), tex_text(r"or are in", font_size=27), MathTex(r"\mathbf{U}", font_size=25, color=fg)).arrange(RIGHT, buff=0.1),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.03).move_to(LEFT * 5.1 + UP * 1.45)

        self.play(Write(invariant), run_time=timing["invariant"] * slow_factor)
        self.wait(timing["after_invariant"] * slow_factor)

        step_1 = self.step_badge("1", purple, fg).move_to([-2.65, 1.55, 0])
        select_label = tex_text(r"Select given clause, $g$", font_size=25).next_to(step_1, RIGHT, buff=0.16)
        self.play(FadeIn(step_1), Write(select_label), run_time=timing["step_1"] * slow_factor)
        self.wait(timing["after_step_1"] * slow_factor)

        u_new = [dot(*unprocessed_points[index][:2], orange) for index in [5, 6, 7, 8, 9]]
        self.play_selection(u_given, processed_points[4], visible_nodes, blue, green, fg, arrow_opacity, 1.0)

        step_2 = self.step_badge("2", purple, fg).move_to([-3.2, -2.2, 0])
        infer_label = VGroup(
            tex_text(r"Inferences between $g$", font_size=23),
            tex_text(r"and processed clauses", font_size=23),
            tex_text(r"are added to $\mathbf{U}$", font_size=23),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.03).next_to(step_2, RIGHT, buff=0.18)

        self.play(FadeIn(step_2), Write(infer_label), run_time=timing["step_2"] * slow_factor)
        self.wait(timing["after_step_2"] * slow_factor)

        subsumption_caption = VGroup(
            tex_text(r"Some clauses", font_size=22, color=red),
            tex_text(r"are eliminated", font_size=22, color=red),
            tex_text(r"(subsumed) by", font_size=22, color=red),
            tex_text(r"or simplified by", font_size=22, color=red),
            tex_text(r"more general", font_size=22, color=red),
            tex_text(r"clauses", font_size=22, color=red),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.04).move_to(RIGHT * 6.15 + UP * 2.0)

        self.play_inferences(u_given, p_nodes, u_new, [
            [-0.72, -0.66, 0], [-0.48, -0.9, 0], [-0.22, -1.14, 0], [0.04, -1.38, 0], [0.32, -1.62, 0]
        ], orange, arrow_opacity, 1.0)

        processed_nodes = [*p_nodes, u_given]
        visible_nodes.extend(u_new)
        elim_nodes, elim_crosses = self.eliminate_subsumed([p_nodes[1], u_blue[3]], subsumption_caption, True, red, 1.0)
        fade_queue = VGroup(*elim_nodes, elim_crosses)
        visible_nodes = [n for n in visible_nodes if n not in elim_nodes]
        processed_nodes = [n for n in processed_nodes if n not in elim_nodes]

        step_3 = self.step_badge("3", purple, fg).move_to([-2.65, 0.62, 0])
        repeat = tex_text(r"Repeat", font_size=25).next_to(step_3, RIGHT, buff=0.16)
        self.play(FadeIn(step_3), Write(repeat), run_time=timing["step_3"] * slow_factor)
        self.wait(timing["after_step_3"] * slow_factor)

        repeat_specs = [
            (u_new[1], processed_points[5], [10, 11], [[-0.64, -0.48, 0], [-0.36, -0.72, 0]]),
            (u_new[3], processed_points[6], [12, 13], [[-0.58, -0.28, 0], [-0.28, -0.52, 0]]),
            (u_new[0], processed_points[7], [14, 15], [[-0.5, -0.08, 0], [-0.2, -0.3, 0]]),
        ]
        for chosen, target, result_indices, junctions in repeat_specs:
            res_nodes = [dot(*unprocessed_points[idx][:2], orange, radius=0.12) for idx in result_indices]
            moved_given = self.play_given_iteration(chosen, target, visible_nodes, processed_nodes, res_nodes, junctions, blue, green, orange, fg, arrow_opacity, timing["repeat_speed"], fade_queue)
            fade_queue = None
            processed_nodes.append(moved_given)
            visible_nodes.extend(res_nodes)
            candidates = [n for n in [*processed_nodes[:-1], *visible_nodes] if n is not moved_given]
            if candidates:
                en, ec = self.eliminate_subsumed([candidates[0]], subsumption_caption, False, red, timing["repeat_speed"])
                fade_queue = VGroup(*en, ec)
                visible_nodes = [n for n in visible_nodes if n not in en]
                processed_nodes = [n for n in processed_nodes if n not in en]

        summary = VGroup(tex_text(r"Infer new clauses until the empty clause is found", font_size=28), tex_text(r"(signifying a proof by contradiction)", font_size=24)).arrange(DOWN, buff=0.15).to_edge(DOWN, buff=0.35)
        self.play(Write(summary), run_time=timing["summary"] * slow_factor)
        self.wait(timing["final_wait"] * slow_factor)

    def show_intro(self):
        timing = {"wait_step": 1.5}
        title = Title("Setup for Given Clause Selection", font_size=40)
        self.play(Write(title))
        self.wait(0.5)

        step1 = Tex(r"1. Initial Set: Axioms ($\mathcal{A}$) and Conjecture ($\mathcal{C}$)", font_size=36).shift(UP * 1.5)
        axioms = MathTex(r"\mathcal{A} = \{ \forall x (P(x) \to Q(x)), P(a) \}", font_size=32, color=BLUE)
        conjecture = MathTex(r"\mathcal{C} = \{ Q(a) \}", font_size=32, color=GREEN)
        group1 = VGroup(axioms, conjecture).arrange(DOWN, buff=0.5).next_to(step1, DOWN, buff=0.5)

        self.play(FadeIn(step1), Write(axioms), Write(conjecture))
        self.wait(timing["wait_step"])

        step2 = Tex(r"2. Negate the Conjecture (Proof by Contradiction)", font_size=36).move_to(step1)
        neg_conjecture = MathTex(r"\neg \mathcal{C} = \{ \neg Q(a) \}", font_size=32, color=RED).move_to(conjecture)
        self.play(FadeOut(step1), FadeIn(step2), Transform(conjecture, neg_conjecture))
        self.wait(timing["wait_step"])

        step3 = Tex(r"3. Convert everything to Clauses (CNF)", font_size=36).move_to(step2)
        clauses = MathTex(r"\mathcal{S} = \{ \neg P(x) \lor Q(x), P(a), \neg Q(a) \}", font_size=32, color=ORANGE).move_to(group1.get_center())
        self.play(FadeOut(step2), FadeIn(step3), Transform(group1, clauses))
        self.wait(timing["wait_step"])

        step4 = Tex(r"4. Prove $\mathcal{S}$ is Unsatisfiable", font_size=36).move_to(step3)
        empty_clause = MathTex(r"\mathcal{S} \vdash \Box", font_size=40, color=YELLOW).next_to(step4, DOWN, buff=1.0)
        method = Tex(r"Using \textbf{Given Clause Selection} to manage search...", font_size=32).next_to(empty_clause, DOWN, buff=0.8)
        self.play(FadeOut(step3), FadeIn(step4), FadeOut(group1), Write(empty_clause), FadeIn(method))
        self.wait(2.0)
        self.play(FadeOut(*self.mobjects))
        self.wait(0.5)

    def step_badge(self, number, fill_color, text_color):
        circle = Circle(radius=0.22, color=WHITE, stroke_width=1.5, fill_color=fill_color, fill_opacity=1)
        label = Tex(number, font_size=28, color=text_color)
        return VGroup(circle, label)

    def play_given_iteration(self, given_node, target_point, visible_nodes, parents, result_nodes, junctions, blue, green, orange, fg, arrow_opacity, speed, fade_mobjects=None):
        scaled = 1 / speed
        self.play_selection(given_node, target_point, visible_nodes, blue, green, fg, arrow_opacity, scaled, fade_mobjects)
        self.play_inferences(given_node, parents, result_nodes, junctions, orange, arrow_opacity, scaled)
        return given_node

    def play_selection(self, given_node, target_point, visible_nodes, blue, green, fg, arrow_opacity, time_scale, fade_mobjects=None):
        reset_animations = [node.animate.set_fill(blue) for node in visible_nodes]
        if fade_mobjects: reset_animations.append(FadeOut(fade_mobjects))
        self.play(*reset_animations, run_time=self.timing["reset_nodes"] * time_scale)
        self.play(given_node.animate.set_fill(green), run_time=self.timing["mark_given"] * time_scale)
        target_point = np.array(target_point, dtype=float)
        select_arrow = Arrow(start=given_node.get_center(), end=target_point, color=fg, buff=0.12, stroke_width=2.4, max_tip_length_to_length_ratio=0.025).set_opacity(arrow_opacity)
        self.play(Create(select_arrow), run_time=self.timing["select_arrow"] * time_scale)
        self.play(given_node.animate.move_to(target_point), run_time=self.timing["move_given"] * time_scale, rate_func=smooth)
        self.play(FadeOut(select_arrow), run_time=self.timing["fade_select_arrow"] * time_scale)

    def play_inferences(self, given_node, parents, result_nodes, junctions, orange, arrow_opacity, time_scale):
        inferences = []
        for index, result_node in enumerate(result_nodes):
            parent = parents[index % len(parents)]
            arrow = self.merged_inference_arrow(given_node, parent, result_node, orange, junctions[index], arrow_opacity)
            inferences.append((arrow, result_node))
        for arrow, result_node in inferences:
            p_paths, o_path = arrow
            self.play(Create(p_paths), run_time=self.timing["parent_inference_arrows"] * time_scale, rate_func=smooth)
            self.play(Create(o_path), run_time=self.timing["outgoing_inference_arrow"] * time_scale, rate_func=smooth)
            self.play(FadeIn(result_node, scale=0.6), run_time=self.timing["inference_node"] * time_scale)
            self.play(FadeOut(arrow), run_time=self.timing["fade_inference_arrow"] * time_scale)
        self.wait(self.timing["after_iteration"] * time_scale)

    def eliminate_subsumed(self, nodes, caption, show_caption, red, speed):
        scaled = 1 / speed
        crosses = VGroup(*[self.cross_for(node, red) for node in nodes])
        animations = [node.animate.set_fill(red).set_opacity(0.55) for node in nodes]
        animations.append(Create(crosses))
        if show_caption: animations.append(Write(caption))
        self.play(*animations, run_time=self.timing["subsumption"] * scaled)
        self.wait(self.timing["after_subsumption"] * scaled)
        return nodes, crosses

    def cross_for(self, node, color):
        center = node.get_center()
        size = node.radius * 1.65
        return VGroup(Line(center + LEFT * size + UP * size, center + RIGHT * size + DOWN * size, color=color, stroke_width=3.0), Line(center + LEFT * size + DOWN * size, center + RIGHT * size + UP * size, color=color, stroke_width=3.0))

    def merged_inference_arrow(self, g, p, r, color, junction, opacity):
        junction = np.array(junction, dtype=float)
        res_center = r.get_center()
        res_dir = (res_center - junction) / np.linalg.norm(res_center - junction)
        res_edge = res_center - res_dir * (r.radius + 0.03)
        pa = self.parent_curve(g.get_center(), junction, res_dir, 0.34, color, opacity)
        pb = self.parent_curve(p.get_center(), junction, res_dir, -0.34, color, opacity)
        concl = self.outgoing_curve(junction, res_edge, res_dir, 0.18, color, opacity)
        tip = Triangle(color=color, fill_color=color, fill_opacity=opacity, stroke_width=0).scale(0.07).move_to(res_edge).rotate(angle_of_vector(res_dir) - PI/2)
        return VGroup(VGroup(pa, pb), VGroup(concl, tip))

    def parent_curve(self, s, j, t, b, c, o):
        d = j - s; l = np.linalg.norm(d); n = np.array([-d[1], d[0], 0]) / (l if l > 0 else 1)
        return CubicBezier(s, s + d * 0.38 + n * b, j - t * min(0.8, l * 0.45), j, color=c, stroke_width=2.2).set_fill(opacity=0).set_stroke(color=c, opacity=o)

    def outgoing_curve(self, j, e, t, b, c, o):
        d = e - j; l = np.linalg.norm(d); n = np.array([-t[1], t[0], 0])
        return CubicBezier(j, j + t * min(0.8, l * 0.45), e - d * 0.35 + n * b, e, color=c, stroke_width=2.2).set_fill(opacity=0).set_stroke(color=c, opacity=o)
