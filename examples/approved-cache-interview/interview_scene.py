"""A separate mechanism-focused rendering of the existing approved narration."""

from pathlib import Path
import json
from manim import *

config.frame_width = 8
config.frame_height = 128 / 9


class CacheInterview(Scene):
    def construct(self):
        timing = json.loads(Path("interview-timing.json").read_text())
        starts = [timing["cues"][str(i)] for i in range(22)]
        self.camera.background_color = "#090c0b"
        yellow, teal, violet, red, white = (
            "#ffd15a",
            "#80dbce",
            "#ba9cff",
            "#ff8189",
            "#e6eeea",
        )

        def text(s, size=21, color=white):
            return Text(
                s,
                font="Noto Sans",
                slant=ITALIC,
                weight=BOLD,
                font_size=size,
                color=color,
            )

        def at(i, offset=0):
            delay = starts[i] + offset - self.time
            if delay > 0:
                self.wait(delay)

        def phone(x):
            body = RoundedRectangle(
                width=0.49, height=0.85, corner_radius=0.09, color=white, stroke_width=2
            )
            speaker = Line(
                LEFT * 0.08, RIGHT * 0.08, color=white, stroke_width=2
            ).move_to(UP * 0.31)
            return VGroup(body, speaker).move_to([x, 4.0, 0])

        def server():
            rack = VGroup()
            for y in (0.18, -0.18):
                frame = RoundedRectangle(
                    width=1.28,
                    height=0.32,
                    corner_radius=0.05,
                    color=violet,
                    stroke_width=2,
                )
                lights = (
                    VGroup(Dot(radius=0.025, color=teal), Dot(radius=0.025, color=teal))
                    .arrange(RIGHT, buff=0.08)
                    .move_to(LEFT * 0.43)
                )
                rack.add(VGroup(frame, lights).shift(UP * y))
            return rack.move_to([0, 2.05, 0])

        def cylinder(x, color):
            body = Rectangle(width=1.36, height=0.82, color=color, stroke_width=2)
            top = Ellipse(width=1.36, height=0.25, color=color, stroke_width=2).move_to(
                body.get_top()
            )
            bottom = ArcBetweenPoints(
                body.get_corner(DL),
                body.get_corner(DR),
                angle=PI / 4,
                color=color,
                stroke_width=2,
            )
            return VGroup(body, top, bottom).move_to([x, -0.75, 0])

        def packet(start, end, color=yellow, duration=0.4):
            p = Dot(start, radius=0.085, color=color)
            self.add(p)
            self.play(p.animate.move_to(end), run_time=duration, rate_func=linear)
            self.remove(p)

        def show_note(s, color=yellow):
            obj = text(s, 22, color).move_to([0, -3.0, 0])
            self.play(FadeIn(obj), run_time=0.3)
            return obj

        def replace_note(old, s, color=yellow):
            new = text(s, 22, color).move_to([0, -3.0, 0])
            self.play(ReplacementTransform(old, new), run_time=0.3)
            return new

        title = text("CACHE STAMPEDE?", 30, yellow).move_to([0, 5.75, 0])
        interviewer = text("INTERVIEWER", 18, violet).move_to([0, -4.0, 0])
        candidate = text("CANDIDATE", 18, teal).move_to([0, -4.0, 0])

        def speaker_now():
            current = "interviewer"
            for segment in timing["segments"]:
                if segment["start"] > self.time:
                    break
                current = segment["speaker"]
            return current

        interviewer.add_updater(
            lambda m: m.set_opacity(1 if speaker_now() == "interviewer" else 0)
        )
        candidate.add_updater(
            lambda m: m.set_opacity(1 if speaker_now() == "candidate" else 0)
        )
        self.add(title, interviewer, candidate)
        clients = VGroup(*[phone(x) for x in (-2.3, -1.15, 0, 1.15, 2.3)])
        app = server()
        cache, db = cylinder(-1.8, teal), cylinder(1.8, violet)
        appname = text("APP", 18, violet).next_to(app, UP, buff=0.12)
        cname = text("CACHE", 18, teal).next_to(cache, DOWN, buff=0.12)
        dbname = text("DATABASE", 18, violet).next_to(db, DOWN, buff=0.12)
        self.play(
            Create(clients),
            Create(app),
            FadeIn(appname),
            Create(cache),
            Create(db),
            FadeIn(cname),
            FadeIn(dbname),
            run_time=0.8,
        )
        value = text("P42: v1", 20, teal).move_to([-1.8, -2.0, 0])
        self.play(FadeIn(value), run_time=0.3)
        at(1)
        expired = text("P42: expired", 20, red).move_to(value)
        self.play(ReplacementTransform(value, expired), run_time=0.35)
        for phone_obj in clients:
            packet(phone_obj.get_bottom(), app.get_top(), duration=0.22)
        at(2)
        for _ in range(3):
            packet(app.get_bottom(), cache.get_top(), duration=0.22)
            packet(cache.get_right(), db.get_left(), red, 0.25)
        at(3)
        pile = (
            VGroup(*[Dot(radius=0.09, color=red) for _ in range(6)])
            .arrange(RIGHT, buff=0.12)
            .move_to([1.8, 0.15, 0])
        )
        self.play(
            LaggedStart(*[FadeIn(p, shift=RIGHT * 0.2) for p in pile], lag_ratio=0.15),
            Indicate(db, color=red),
            run_time=0.8,
        )
        note = show_note("ONE KEY  →  MANY DATABASE QUERIES", red)
        at(4)
        note = replace_note(note, "CAN WE SERVE STALE DATA?")
        at(5)
        options = (
            VGroup(
                text("LISTING: MAYBE", 19, teal), text("BALANCE: MAYBE NOT", 19, red)
            )
            .arrange(DOWN, buff=0.2)
            .move_to([0, -2.35, 0])
        )
        self.play(FadeIn(options), run_time=0.4)
        at(6)
        self.play(FadeOut(options), FadeOut(pile), run_time=0.3)
        stale = text("P42: v1 STALE", 20, yellow).move_to(expired)
        self.play(ReplacementTransform(expired, stale), run_time=0.4)
        note = replace_note(note, "KEEP A BOUNDED OLD VALUE")
        at(7)
        packet(app.get_bottom(), cache.get_top(), duration=0.35)
        packet(cache.get_top(), app.get_bottom(), teal, 0.35)
        note = replace_note(note, "RETURN STALE  +  TRY REFRESH")
        at(8)
        lock = VGroup(
            Arc(radius=0.22, start_angle=0, angle=PI, color=yellow).shift(UP * 0.13),
            Rectangle(width=0.53, height=0.4, color=yellow, stroke_width=2).shift(
                DOWN * 0.12
            ),
        )
        lock.move_to([0, 0.15, 0])
        self.play(Create(lock), run_time=0.4)
        packet(app.get_bottom(), db.get_top(), yellow, 0.5)
        note = replace_note(note, "ONE WORKER REFRESHES")
        at(9)
        for phone_obj in clients[:3]:
            packet(phone_obj.get_bottom(), app.get_top(), duration=0.2)
            packet(cache.get_top(), app.get_bottom(), teal, 0.2)
        note = replace_note(note, "OTHERS RECEIVE STALE DATA")
        at(10)
        packet(db.get_left(), cache.get_right(), teal, 0.5)
        fresh = text("P42: v2 FRESH", 20, teal).move_to(stale)
        self.play(ReplacementTransform(stale, fresh), FadeOut(lock), run_time=0.4)
        packet(cache.get_top(), app.get_bottom(), teal, 0.4)
        note = replace_note(note, "NEW VALUE SERVED", teal)
        at(11)
        self.play(FadeIn(lock), run_time=0.3)
        timer = text("LEASE: 5s → 0s", 19, yellow).move_to([0, -0.55, 0])
        self.play(FadeIn(timer), run_time=0.3)
        note = replace_note(note, "EXPIRES IF WORKER CRASHES")
        at(12)
        token = text("OWNER: A ≠ B", 21, red).move_to([0, -1.5, 0])
        self.play(FadeIn(token), run_time=0.3)
        note = replace_note(note, "ONLY OWNER RELEASES")
        at(13)
        version = text("OLD WRITE v1  ✕", 22, red).move_to([0, 0.7, 0])
        self.play(FadeIn(version), run_time=0.3)
        note = replace_note(note, "REJECT LATE WRITES")
        at(14)
        self.play(FadeOut(VGroup(lock, timer, token, version, fresh)), run_time=0.4)
        empty = text("P42: EMPTY / TOO OLD", 19, red).move_to([-1.8, -2, 0])
        self.play(FadeIn(empty), run_time=0.3)
        note = replace_note(note, "NO SAFE STALE VALUE")
        at(15)
        waits = (
            VGroup(*[Dot(radius=0.09, color=yellow) for _ in range(4)])
            .arrange(RIGHT, buff=0.13)
            .move_to([0, 1.1, 0])
        )
        self.play(FadeIn(waits), run_time=0.3)
        packet(app.get_bottom(), db.get_top(), yellow, 0.5)
        note = replace_note(note, "ONE REFRESH  ·  BOUNDED WAIT")
        at(16)
        self.play(FadeOut(waits), run_time=0.3)
        gate = text("LIMIT  ·  TIMEOUT  ·  BACKOFF", 19, yellow).move_to([0, 0.15, 0])
        self.play(FadeIn(gate), run_time=0.3)
        note = replace_note(note, "CAP DATABASE PRESSURE")
        at(17)
        self.play(Indicate(db, color=teal), run_time=0.5)
        note = replace_note(note, "PROTECT DATABASE", teal)
        at(18)
        self.play(FadeOut(VGroup(gate, empty)), run_time=0.3)
        keys = (
            VGroup(*[text(s, 20, teal) for s in ("A → 10s", "B → 13s", "C → 17s")])
            .arrange(DOWN, buff=0.18)
            .move_to([0, -0.1, 0])
        )
        self.play(LaggedStart(*[FadeIn(k) for k in keys], lag_ratio=0.2), run_time=0.6)
        note = replace_note(note, "JITTER SPREADS DIFFERENT KEYS")
        at(19)
        self.play(Indicate(keys[0], color=red), run_time=0.4)
        note = replace_note(note, "ONE HOT KEY STILL NEEDS CONTROL", red)
        at(20)
        self.play(FadeOut(keys), run_time=0.3)
        stats = (
            VGroup(
                *[
                    text(s, 19, teal)
                    for s in (
                        "MISSES",
                        "STALE RESPONSES",
                        "REFRESH TIME",
                        "LOCKS",
                        "DB LOAD",
                    )
                ]
            )
            .arrange(DOWN, buff=0.15)
            .move_to([0, -0.2, 0])
        )
        self.play(
            LaggedStart(*[FadeIn(s) for s in stats], lag_ratio=0.15), run_time=0.7
        )
        note = replace_note(note, "MEASURE THE RESULT")
        at(21)
        self.play(FadeOut(stats), run_time=0.3)
        note = replace_note(note, "SET FRESHNESS + FAILURE POLICY")
        end = timing["duration"]
        if self.time < end:
            self.wait(end - self.time)
