## Memories: the CG album, built from the original album sheets.
## A card unlocks once any variant of its CG has been shown in the story.

## CG folders in the order of the thumbnails on gui/album_thum.png (5 per row).
define kan_album_order = (
    "clubroom_tea", "spa_lounge", "karaoke_party", "onsen_group", "clubroom_group",
    "komachi_closeup", "panda_shooting", "coffee_cup", "horror_house", "yui_sunset",
    "yukino_sunset", "chocolate_making", "yui_comforted", "yukino_flowers", "yukino_wedding_kiss",
    "yukino_wedding_pose", "bench_trio", "souvenir_trio", "cafe_terrace_trio", "yukino_bench",
    "yui_bench_far", "yui_cafe", "yui_keychain_shop", "yui_valentine", "onsen_yukino_yui",
    "yui_chocolate_gift", "yui_baby", "yui_nursery_meal", "iroha_selfie", "iroha_chin_rest",
    "iroha_tears", "iroha_stage", "onsen_trio", "iroha_kiss", "saki_bento",
    "saki_laptop", "saki_storytelling", "saki_gift", "saki_group_photo", "saki_cheek_kiss",
    "saika_climbing", "saika_handshake", "onsen_saika", "saika_closeup", "hiratsuka_meal",
    "hiratsuka_bowling", "hiratsuka_bar", "hiratsuka_night_view", "hiratsuka_window", "hiratsuka_wedding_kiss",
    "hiratsuka_wedding_dress", "yui_ride", "onsen_saki_keika", "onsen_yukino_hachiman", "onsen_yui_hachiman",
    "hiratsuka_station", "onsen_yui_yukino", "sauna_boys", "yui_kiss", "onsen_iroha_hachiman",
)

init python:
    def kan_album_seen(name):
        """The variants of a CG the player has already seen, in variant order."""
        prefix = "ev %s " % name
        return sorted(i for i in renpy.list_images() if i.startswith(prefix) and renpy.seen_image(i))

style kan_album_bar:
    bar_vertical True
    bar_invert True
    xsize 36
    ysize 742
    base_bar Transform(Crop((1964, 0, 10, 742), "gui/album.png"), xpos=13)
    thumb Crop((1925, 1, 36, 36), "gui/album.png")
    unscrollable "hide"

screen memories():

    tag menu

    add Crop((0, 0, 1920, 1080), "gui/album.png")

    vpgrid:
        id "kan_album"
        cols 4
        spacing 30
        pos (105, 195)
        xysize (1690, 787)
        mousewheel True
        draggable True
        pagekeys True

        for index, name in enumerate(kan_album_order):
            $ pictures = kan_album_seen(name)
            if pictures:
                imagebutton:
                    padding (0, 0)
                    idle Crop((index % 5 * 402, index // 5 * 227, 400, 225), "gui/album_thum.png")
                    hover_foreground Crop((2, 1086, 400, 225), "gui/album.png")
                    hover_sound gui.hover_sound
                    activate_sound gui.sound_confirm
                    action Show("kan_album_view", dissolve, pictures=pictures)
            else:
                add Crop((406, 1086, 400, 225), "gui/album.png")

    vbar:
        style "kan_album_bar"
        value YScrollValue("kan_album")
        pos (1822, 217)

    vbox:
        xpos gui.navigation_xpos
        yalign 1.0
        yoffset -2

        use add_button(_("Return"), Return())

    if main_menu:
        key "game_menu" action ShowMenu("main_menu")

## Full screen CG: each click goes to the next seen variant, then closes.
screen kan_album_view(pictures):

    modal True
    zorder 200

    default index = 0

    add pictures[index]

    button:
        xysize (1920, 1080)
        background None
        action If(index + 1 < len(pictures),
            SetScreenVariable("index", index + 1),
            Hide("kan_album_view", dissolve))

    key "game_menu" action Hide("kan_album_view", dissolve)
