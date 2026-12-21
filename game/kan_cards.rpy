# Choice cards: the face-down cards that flip over for a "where do I go?" prompt (ch01).
# One card per menu choice, any number of choices. Use it from a menu:
#
#     menu (screen="kan_cards"):
#         "Now, where do I go..."
#         "Hallway":
#             jump ...
#         "Entrance":
#             jump ...
#
# English captions sit near the top, above the artwork on the original card faces.
#
# Timeline (seconds from the screen showing): the backs fade in, hold, flip over to the faces,
# then wait for a click. The picked card turns lit, the others flip edge-on and vanish, the picked
# card holds and fades, and the menu returns. Every animation is a function of the clock in
# KanCards, so the layout holds for any card count and nothing depends on ATL events.

define kan_card_back = Crop((1930, 0, 324, 466), "images/system/data01.webp")
define kan_card_highlight = Crop((2254, 0, 324, 466), "images/system/data01.webp")
define kan_card_idle = Crop((2578, 0, 324, 466), "images/system/data01.webp")

init python:
    import time

    class KanCards(object):
        """Clock and layout of the one card prompt on screen. Class attributes, so it is never saved."""

        WIDTH, HEIGHT = 324, 466
        BODY_WIDTH = 286
        CENTER_Y = 425
        PITCH = 510  # distance between card centers when there is room
        MARGIN = 40  # smallest gap between neighbours before the cards shrink
        FIELD = 1840  # width the row may use

        BACK_IN = 0.3
        FLIP_AT = 1.0
        FLIP = 0.2
        READY = FLIP_AT + 2 * FLIP
        LEAVE = 0.2
        HOLD = 0.4
        FADE = 0.45

        t0 = 0.0
        pick = None  # (card index, time of the click)

        @classmethod
        def begin(cls):
            cls.t0 = time.time()
            cls.pick = None

        @classmethod
        def now(cls):
            return time.time() - cls.t0

        @classmethod
        def choose(cls, index):
            if cls.pick is None and cls.now() >= cls.READY:
                cls.pick = (index, cls.now())

        @classmethod
        def picked(cls, index):
            return cls.pick is not None and cls.pick[0] == index

        @classmethod
        def finished(cls):
            return cls.pick is not None and cls.now() - cls.pick[1] >= cls.HOLD + cls.FADE

        @classmethod
        def poll(cls, actions):
            if cls.finished():
                return renpy.run(actions[cls.pick[0]])

        @classmethod
        def layout(cls, count):
            """(zoom, pitch) that fit `count` cards in the row."""
            if count <= 1:
                return 1.0, 0
            body = cls.BODY_WIDTH
            if (count - 1) * cls.PITCH + body <= cls.FIELD:
                return 1.0, cls.PITCH
            pitch = (cls.FIELD - body) / (count - 1)
            if pitch >= body + cls.MARGIN:
                return 1.0, pitch
            zoom = cls.FIELD / (count * body + (count - 1) * cls.MARGIN)
            return zoom, body * zoom + cls.MARGIN * zoom

        @classmethod
        def animating(cls):
            return cls.now() < cls.READY + 0.05 or (cls.pick is not None and not cls.finished())

        @staticmethod
        def ease(t):
            t = min(max(t, 0.0), 1.0)
            return t * t * (3 - 2 * t)

        @classmethod
        def pose(cls, index):
            """(horizontal scale, opacity) of one card now."""
            t = cls.now()
            alpha = min(t / cls.BACK_IN, 1.0)
            x = 1.0
            if cls.FLIP_AT <= t < cls.FLIP_AT + cls.FLIP:
                x = 1.0 - cls.ease((t - cls.FLIP_AT) / cls.FLIP)
            elif cls.FLIP_AT + cls.FLIP <= t < cls.READY:
                x = cls.ease((t - cls.FLIP_AT - cls.FLIP) / cls.FLIP)
            if cls.pick is not None:
                since = t - cls.pick[1]
                if cls.pick[0] != index:
                    x = max(1.0 - since / cls.LEAVE, 0.0)
                    if since >= cls.LEAVE:
                        alpha = 0.0
                else:
                    alpha = 1.0 - min(max((since - cls.HOLD) / cls.FADE, 0.0), 1.0)
            return x, alpha

    def kan_card_fx(index, zoom):
        def fx(trans, st, at):
            x, alpha = KanCards.pose(index)
            trans.xzoom = max(x, 0.001)
            trans.zoom = zoom
            trans.alpha = alpha
            return 0 if KanCards.animating() else None
        return Transform(function=fx, align=(0.5, 0.5))

    def kan_card_side(st, at, back, face):
        until_flip = KanCards.FLIP_AT + KanCards.FLIP - KanCards.now()
        if until_flip > 0:
            return back, until_flip
        return face, None


define kan_card_idle_side = DynamicDisplayable(kan_card_side, kan_card_back, kan_card_idle)
define kan_card_highlight_side = DynamicDisplayable(kan_card_side, kan_card_back, kan_card_highlight)


style kan_card_text:
    font gui.interface_text_font
    size 40
    color "#000"
    text_align 0.5
    xalign 0.5
    ypos 34
    xmaximum 254


screen kan_card(index, caption, zoom, enabled=True):
    button:
        xysize (KanCards.WIDTH, KanCards.HEIGHT)
        idle_background kan_card_idle_side
        insensitive_background kan_card_idle_side
        hover_background kan_card_highlight_side
        selected_background kan_card_highlight_side
        selected KanCards.picked(index)
        hover_sound gui.hover_sound
        activate_sound gui.sound_start
        action (Function(KanCards.choose, index) if enabled else None)
        at kan_card_fx(index, zoom)

        add DynamicDisplayable(kan_card_side, Null(), Text(caption, style="kan_card_text"))


screen kan_cards(items, replay=False):
    $ choices = items if replay else [i for i in items if i.action]
    $ staggered = replay and len(choices) == 6
    $ zoom, pitch = (1.0, KanCards.PITCH) if staggered else KanCards.layout(len(choices))

    on "show" action Function(KanCards.begin)
    timer 0.05 repeat True action Function(KanCards.poll, [i.action for i in choices], _update_screens=False)

    for index, item in enumerate(choices):
        fixed:
            xysize (int(KanCards.WIDTH * zoom), int(KanCards.HEIGHT * zoom))
            if staggered:
                xcenter (313 + (index // 2) * pitch + (index % 2) * 263)
                ycenter (225 if index % 2 == 0 else 691)
            else:
                xcenter int(config.screen_width / 2 + (index - (len(choices) - 1) / 2.0) * pitch)
                ycenter KanCards.CENTER_Y
            use kan_card(index, item.caption, zoom, item.action is not None)
