## Key Config ##################################################################
##
## Lets the player rebind the keyboard keys of the main game actions. Reached from the
## Options page. A choice is stored in persistent.keybinds as {keymap name: [key1, key2]}
## (None = empty slot, keys like "K_PAGEUP"). An action that is missing from the dict keeps
## Ren'Py's own bindings. An action that is in the dict gets exactly its two slots on the
## keyboard; its mouse bindings and the extras in KAN_KEY_ACTIONS stay.

default persistent.keybinds = {}

## The slot being changed, (keymap name, slot index), or None.
default kan_listening = None

init -1 python:
    from renpy import pygame as kan_pygame

    ## (keymap name, label, prefix put in front of the chosen key, default slots, extras kept)
    ## The prefix keeps a binding's behaviour: "anyrepeat_" repeats while held, "anymod_" works
    ## with modifiers down, "noshift_" ignores Shift+letter.
    KAN_KEY_ACTIONS = [
        ("dismiss", _("Advance Text"), "", ["K_RETURN", "K_SPACE"], []),
        ("rollback", _("Rollback"), "anyrepeat_", ["K_PAGEUP", None], []),
        ("rollforward", _("Roll Forward"), "anyrepeat_", ["K_PAGEDOWN", None], []),
        ("skip", _("Skip (Hold)"), "anymod_", ["K_LCTRL", "K_RCTRL"], []),
        ("toggle_skip", _("Skip (Toggle)"), "", ["K_TAB", None], []),
        ("hide_windows", _("Hide Interface"), "noshift_", ["K_h", None], []),
        ("screenshot", _("Screenshot"), "noshift_", ["K_s", None], ["alt_K_s", "alt_shift_K_s"]),
        ("toggle_fullscreen", _("Fullscreen"), "noshift_", ["K_f", "K_F11"], ["alt_K_RETURN", "alt_K_KP_ENTER"]),
        ("game_menu", _("Menu"), "", ["K_ESCAPE", None], []),
    ]

    KAN_KEY_NAMES = {
        "K_RETURN": _("Enter"), "K_KP_ENTER": _("Keypad Enter"), "K_SPACE": _("Space"),
        "K_ESCAPE": _("Esc"), "K_TAB": _("Tab"), "K_BACKSPACE": _("Backspace"),
        "K_DELETE": _("Delete"), "K_INSERT": _("Insert"), "K_HOME": _("Home"), "K_END": _("End"),
        "K_PAGEUP": _("Page Up"), "K_PAGEDOWN": _("Page Down"),
        "K_UP": _("Up"), "K_DOWN": _("Down"), "K_LEFT": _("Left"), "K_RIGHT": _("Right"),
        "K_LCTRL": _("Left Ctrl"), "K_RCTRL": _("Right Ctrl"),
        "K_LSHIFT": _("Left Shift"), "K_RSHIFT": _("Right Shift"),
        "K_LALT": _("Left Alt"), "K_RALT": _("Right Alt"),
        "K_CAPSLOCK": _("Caps Lock"), "K_PRINTSCREEN": _("Print Screen"),
        "K_PERIOD": ".", "K_COMMA": ",", "K_SLASH": "/", "K_SEMICOLON": ";", "K_MINUS": "-",
    }

    ## pygame key code -> keysym ("K_h"), for the keys Ren'Py can bind.
    KAN_KEYSYM_BY_CODE = {}
    for _kan_name, _kan_code in sorted(vars(kan_pygame.constants).items()):
        if _kan_name.startswith("K_") and isinstance(_kan_code, int):
            KAN_KEYSYM_BY_CODE[_kan_code] = _kan_name

    def kan_key_label(keysym):
        """The text on a key slot."""
        if not keysym:
            return _("None")
        if keysym in KAN_KEY_NAMES:
            return KAN_KEY_NAMES[keysym]
        name = keysym[2:]
        if name.startswith("KP_"):
            return _("Keypad ") + name[3:].title()
        return name.upper() if len(name) <= 3 else name.title()

    def kan_action(name):
        for action in KAN_KEY_ACTIONS:
            if action[0] == name:
                return action

    def kan_slots(name):
        """The two keys now bound to an action."""
        saved = persistent.keybinds.get(name)
        return list(saved) if saved is not None else list(kan_action(name)[3])

    def kan_apply_keybinds():
        """Writes persistent.keybinds into config.keymap and drops Ren'Py's cached lookups."""
        if persistent.keybinds is None:
            persistent.keybinds = {}
        for name, label, prefix, defaults, extras in KAN_KEY_ACTIONS:
            saved = persistent.keybinds.get(name)
            if saved is None:
                config.keymap[name] = list(config.default_keymap[name])
                continue
            fixed = [k for k in config.default_keymap[name] if k.startswith("mouse")]
            config.keymap[name] = fixed + extras + [prefix + k for k in saved if k]
        renpy.clear_keymap_cache()

    def kan_save_keybinds(slots_by_action):
        for name, slots in slots_by_action.items():
            if slots == list(kan_action(name)[3]):
                persistent.keybinds.pop(name, None)
            else:
                persistent.keybinds[name] = slots
        renpy.save_persistent()
        kan_apply_keybinds()

    def kan_set_listening(value):
        """Waits for a key for a slot, or stops waiting (None). A modal screen takes the key,
        so Esc and clicks never reach the menu below."""
        store.kan_listening = value
        if value:
            renpy.show_screen("keybind_capture")
        else:
            renpy.hide_screen("keybind_capture")

    def kan_listen(name, slot):
        kan_set_listening((name, slot))

    def kan_clear_slot(name, slot):
        slots = kan_slots(name)
        slots[slot] = None
        kan_set_listening(None)
        kan_save_keybinds({name: slots})

    def kan_assign(name, slot, keysym):
        """Binds keysym to a slot. A key that another slot already has swaps places with it."""
        slots = kan_slots(name)
        changes = {name: slots}
        previous = slots[slot]
        slots[slot] = keysym
        for other, _l, _p, _d, _e in KAN_KEY_ACTIONS:
            other_slots = slots if other == name else kan_slots(other)
            for i, k in enumerate(other_slots):
                if k == keysym and (other, i) != (name, slot):
                    other_slots[i] = previous
                    changes[other] = other_slots
        kan_set_listening(None)
        kan_save_keybinds(changes)

    def kan_reset_action(name):
        kan_set_listening(None)
        persistent.keybinds.pop(name, None)
        renpy.save_persistent()
        kan_apply_keybinds()

    def kan_reset_all_keybinds():
        kan_set_listening(None)
        persistent.keybinds.clear()
        renpy.save_persistent()
        kan_apply_keybinds()

    class KanKeyCapture(renpy.Displayable):
        """Takes the next key press while a slot is waiting. Esc or any click cancels."""

        def render(self, width, height, st, at):
            return renpy.Render(width, height)

        def event(self, ev, x, y, st):
            if store.kan_listening is None:
                return None
            if ev.type == kan_pygame.KEYDOWN:
                keysym = KAN_KEYSYM_BY_CODE.get(ev.key)
                if not ev.repeat and keysym and keysym != "K_UNKNOWN":
                    name, slot = store.kan_listening
                    if keysym == "K_ESCAPE":
                        kan_set_listening(None)
                    else:
                        kan_assign(name, slot, keysym)
                    renpy.restart_interaction()
                raise renpy.IgnoreEvent()
            if ev.type == kan_pygame.MOUSEBUTTONDOWN:
                kan_set_listening(None)
                renpy.restart_interaction()
                raise renpy.IgnoreEvent()
            return None

init 10 python:
    kan_apply_keybinds()

## Screen #######################################################################

screen keybinds():

    tag menu

    use game_menu(_("Key Config"), back=ShowMenu("preferences")):

        add gui.game_menu_options at top:
            xoffset 868
            yoffset -254

        ## Everything below is placed in screen coordinates: the content area starts at (640, 254).
        fixed:
            pos (-640, -254)
            xysize (1920, 1080)

            for i, (name, label, prefix, defaults, extras) in enumerate(KAN_KEY_ACTIONS):

                $ y = 168 + i * 80
                $ slots = kan_slots(name)

                add Frame("gui/option_active.png", 24, 24, xsize=1778, ysize=72) xpos 89 ypos y

                text label xpos 150 ypos y + 8 size 46 color "#000000"

                for s in range(2):
                    $ here = kan_listening == (name, s)

                    textbutton (_("Press a key...") if here else kan_key_label(slots[s])):
                        xpos 700 + s * 380
                        ypos y + 9
                        xsize 350
                        ysize 54
                        background Frame("gui/option_active.png" if here else "gui/option_idle.png", 24, 24)
                        hover_background Frame("gui/option_active.png" if here else "gui/option_idle.png", 24, 24)
                        selected here
                        text_size 40
                        text_xalign 0.5
                        text_yalign 0.5
                        text_color "#000000"
                        text_hover_color "#00c4f4"
                        text_selected_color "#00c4f4"
                        action Function(kan_listen, name, s)
                        alternate Function(kan_clear_slot, name, s)
                        activate_sound gui.sound_confirm
                        hover_sound gui.hover_sound

                if name in persistent.keybinds:
                    textbutton _("Reset"):
                        xpos 1500
                        ypos y + 12
                        text_size 40
                        text_style "options_button_text"
                        action Function(kan_reset_action, name)

            text _("Click a key to change it. Right-click to clear it. Esc cancels."):
                xpos 400
                ypos 930
                size 34
                color "#000000"

            fixed:
                xpos 1500
                ypos 925
                xysize (295, 72)
                use add_button(_("Defaults"), Function(kan_reset_all_keybinds))


## Shown on top of the page while a slot waits for a key. Modal, so the page below (and its
## Esc / right-click "game menu" keys) gets nothing.
screen keybind_capture():
    modal True
    zorder 300

    add KanKeyCapture()
