default kan_story_choices = {}
default kan_story_visits = set()
default persistent.kan_cleared_endings = frozenset()

init -10 python:
    from enum import StrEnum

    class KanPrompt(StrEnum):
        COMMON_02 = "common_02"
        COMMON_06 = "common_06"
        OUTING = "outing"
        FESTIVAL = "festival"
        FINALE = "finale"
        ZOO_ANIMAL = "zoo_animal"
        ACTIVITY = "activity"

    class KanRoute(StrEnum):
        YUKINO = "yukino"
        YUI = "yui"
        IROHA = "iroha"
        SAIKA = "saika"
        HIRATSUKA = "hiratsuka"
        SAKI = "saki"
        BAD = "bad"

    class KanChoice(StrEnum):
        HALLWAY = "hallway"
        ENTRANCE = "entrance"
        STATION = "station"
        ROOF = "roof"

        DESTINY_LAND = "destiny_land"
        DESTINY_SEA = "destiny_sea"
        CHIBA_HARBOR = "chiba_harbor"
        BOULDERING_GYM = "bouldering_gym"
        GOURMET_SPOT = "gourmet_spot"
        ZOO = "zoo"

        CONCERT = "concert"
        CHOCOLATE_CLASS = "chocolate_class"
        A_CAPPELLA = "a_cappella"
        VALENTINES_HISTORY = "valentines_history"
        CHAMBER_PR = "chamber_pr"
        PLAY = "play"

        REST_AREA = "rest_area"
        CAFE = "cafe"
        WINDOW_SHOPPING = "window_shopping"
        SOUVENIR_SHOP = "souvenir_shop"
        FOOD_STALLS = "food_stalls"
        STAGE = "stage"
        TENNIS_COURT = "tennis_court"
        TAIWAN = "taiwan"
        RED_PANDA = "red_panda"
        CLASSROOM = "classroom"
        CHEETAH = "cheetah"
        SLOTH = "sloth"

        PANSAN_SHOOTING_PARTY = "pansan_shooting_party"
        COFFEE_CUPS = "coffee_cups"
        HAUNTED_HOUSE = "haunted_house"
        PLUSH_TOYS = "plush_toys"
        KEYCHAIN = "keychain"
        SWEETS = "sweets"
        SEAFOOD_RESTAURANT = "seafood_restaurant"
        PANCAKE_SHOP = "pancake_shop"
        BEAUTY_SALON = "beauty_salon"
        SCHOOL_HALLWAY = "school_hallway"
        SCHOOLYARD = "schoolyard"
        SCHOOL_BUILDING_FRONT = "school_building_front"
        KARAOKE = "karaoke"
        BOWLING = "bowling"
        DARTS = "darts"
        YUKINO_IDEA = "yukino_idea"
        YUI_IDEA = "yui_idea"
        HIRATSUKA_IDEA = "hiratsuka_idea"


# Outing: (route, required festival event, final choice).
define KAN_ROUTE_RULES = {
    KanChoice.DESTINY_LAND: (KanRoute.YUKINO, KanChoice.CONCERT, KanChoice.REST_AREA),
    KanChoice.DESTINY_SEA: (KanRoute.YUI, KanChoice.CHOCOLATE_CLASS, KanChoice.CAFE),
    KanChoice.CHIBA_HARBOR: (KanRoute.IROHA, KanChoice.A_CAPPELLA, None),
    KanChoice.BOULDERING_GYM: (KanRoute.SAIKA, KanChoice.VALENTINES_HISTORY, KanChoice.TAIWAN),
    KanChoice.GOURMET_SPOT: (KanRoute.HIRATSUKA, KanChoice.CHAMBER_PR, None),
    KanChoice.ZOO: (KanRoute.SAKI, KanChoice.PLAY, None),
}

# What the clear notice calls each ending.
define KAN_ENDING_TITLES = {
    KanRoute.YUKINO: "雪乃エンド：ひとつのゴールへと",
    KanRoute.YUI: "Yui end: Thanks for the food!",
    KanRoute.IROHA: "Iroha End: I Love You",
    KanRoute.HIRATSUKA: "Hiratsuka ending: I hope all normies drop dead!",
    KanRoute.SAKI: "Kawasaki end: Thanks. I love you.",
}

define KAN_MAIN_ROUTES = frozenset((KanRoute.YUKINO, KanRoute.YUI, KanRoute.IROHA))
define KAN_SIDE_ROUTE_CHOICES = {
    KanRoute.HIRATSUKA: ((KanPrompt.COMMON_02, KanChoice.HALLWAY), (KanPrompt.COMMON_06, KanChoice.HALLWAY)),
    KanRoute.SAKI: ((KanPrompt.COMMON_02, KanChoice.STATION), (KanPrompt.COMMON_06, KanChoice.ROOF)),
}

define KAN_ROUTE_VISITS = {
    KanRoute.YUKINO: (KanChoice.PANSAN_SHOOTING_PARTY, KanChoice.COFFEE_CUPS, KanChoice.HAUNTED_HOUSE),
    KanRoute.YUI: (KanChoice.PLUSH_TOYS, KanChoice.KEYCHAIN, KanChoice.SWEETS),
    KanRoute.IROHA: (KanChoice.SEAFOOD_RESTAURANT, KanChoice.PANCAKE_SHOP, KanChoice.BEAUTY_SALON),
    KanRoute.HIRATSUKA: (KanChoice.SCHOOL_HALLWAY, KanChoice.SCHOOLYARD, KanChoice.SCHOOL_BUILDING_FRONT),
    KanRoute.SAKI: (KanChoice.YUKINO_IDEA, KanChoice.YUI_IDEA, KanChoice.HIRATSUKA_IDEA),
}

init python:
    def kan_outing_unlocked(outing, choices, cleared):
        route = KAN_ROUTE_RULES[outing][0]
        # every route is open in development; builds (developer off) keep the unlock rules
        if config.developer or route in KAN_MAIN_ROUTES:
            return True
        return len(KAN_MAIN_ROUTES & cleared) >= 2 and all(
            choices.get(prompt) == option
            for prompt, option in KAN_SIDE_ROUTE_CHOICES.get(route, ())
        )

    def kan_story_route(choices, cleared):
        outing = choices.get(KanPrompt.OUTING)
        if outing is not None and kan_outing_unlocked(outing, choices, cleared):
            route, festival, _finale = KAN_ROUTE_RULES[outing]
            if choices.get(KanPrompt.FESTIVAL) == festival:
                return route.value
        return None

    def kan_unvisited_route_stops(route, visits):
        return tuple(stop.value for stop in KAN_ROUTE_VISITS.get(route, ()) if stop not in visits)

    def kan_bad_end_path(choices, cleared):
        return (
            choices.get(KanPrompt.OUTING) == KanChoice.ZOO
            and kan_outing_unlocked(KanChoice.ZOO, choices, cleared)
            and choices.get(KanPrompt.ZOO_ANIMAL) == KanChoice.RED_PANDA
            and choices.get(KanPrompt.FESTIVAL) == KanChoice.A_CAPPELLA
        )

    def kan_story_ending(choices, visits, cleared):
        route = kan_story_route(choices, cleared)
        if route is None:
            if choices.get(KanPrompt.FINALE) == KanChoice.CLASSROOM and kan_bad_end_path(choices, cleared):
                return KanRoute.BAD.value
            return None

        if kan_unvisited_route_stops(route, visits):
            return None
        finale = KAN_ROUTE_RULES[choices[KanPrompt.OUTING]][2]
        if finale is not None and choices.get(KanPrompt.FINALE) != finale:
            return None
        return route

    def kan_story_cards(cards, allowed=None):
        items = [
            (
                caption,
                choice.value if (allowed is None or choice in allowed) and renpy.has_label(label) else None,
            )
            for choice, (caption, label) in cards.items()
        ]
        return renpy.display_menu(items, screen="kan_cards", _kwargs={"replay": True})
