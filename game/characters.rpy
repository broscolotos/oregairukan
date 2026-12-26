# Speaking characters. The variable name is the character tag of docs/character-naming.md: the
# same tag as the sprite and as the `<name> (<tag>)` speaker of the decoded script.
# extras/scripts/kan_rpy.py reads the `define` lines below to turn a speaker into a character.
# The name is the one on the name plate in the English playthrough videos.
#
# image= is the sprite tag, so the mouth moves while that character's voice line plays
# (game/kan_sprites.rpy). Hachiman and Taishi have no sprite set yet, so they have none.
# Named speakers use the blue plate by default; kind=female selects the pink plate.

define male = Character(None)
define female = Character(None, namebox_style="namebox_pink")

define hachiman = Character("Hikigaya", kind=male)
define taishi = Character("Taishi", kind=male)
define saika = Character("Totsuka", kind=male, image="saika")
define hayama = Character("Hayama", kind=male, image="hayama")
define zaimokuza = Character("Zaimokuza", kind=male, image="zaimokuza")
define tobe = Character("Tobe", kind=male, image="tobe")
define tamanawa = Character("Tamanawa", kind=male, image="tamanawa")

define yui = Character("Yuigahama", kind=female, image="yui")
define yukino = Character("Yukinoshita", kind=female, image="yukino")
define iroha = Character("Isshiki", kind=female, image="iroha")
define hiratsuka = Character("Hiratsuka", kind=female, image="hiratsuka")
define komachi = Character("Komachi", kind=female, image="komachi")
define saki = Character("Kawasaki", kind=female, image="saki")
define keika = Character("Keika", kind=female, image="keika")
define haruno = Character("Haruno", kind=female, image="haruno")
define yumiko = Character("Miura", kind=female, image="yumiko")
# the video of ch01_yui_03 labels her by first name
define yumiko_first = Character("Yumiko", kind=female, image="yumiko")
define ebina = Character("Ebina", kind=female, image="ebina")
define meguri = Character("Shiromeguri", kind=female, image="meguri")
define kaori = Character("Orimoto", kind=female, image="kaori")

# A girl or woman the player cannot name yet. Her head is shown with kan_head_silhouette.
define unknown_female = Character("???", kind=female)
