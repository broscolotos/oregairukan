# Speaking characters. The variable name is the character tag of docs/character-naming.md: the
# same tag as the sprite and as the `<name> (<tag>)` speaker of the decoded script.
# extras/scripts/kan_rpy.py reads the `define` lines below to turn a speaker into a character.
#
# image= is the sprite tag, so the mouth moves while that character's voice line plays
# (game/kan_sprites.rpy). Hachiman and Taishi have no sprite set yet, so they have none.
# kind= picks the name plate: blue for male characters, pink for female ones. Speakers not defined
# here (ふたり, ？？？, extras) get their name with no plate.

define male = Character(None, namebox_style="namebox_blue")
define female = Character(None, namebox_style="namebox_pink")

define hachiman = Character("Hachiman Hikigaya", kind=male)
define taishi = Character("Taishi Kawasaki", kind=male)
define saika = Character("Saika Totsuka", kind=male, image="saika")
define hayama = Character("Hayato Hayama", kind=male, image="hayama")
define zaimokuza = Character("Zaimokuza Yoshiteru", kind=male, image="zaimokuza")
define tobe = Character("Sho Tobe", kind=male, image="tobe")
define tamanawa = Character("Tamanawa", kind=male, image="tamanawa")

define yui = Character("Yui Yuigahama", kind=female, image="yui")
define yukino = Character("Yukino Yukinoshita", kind=female, image="yukino")
define iroha = Character("Iroha Isshiki", kind=female, image="iroha")
define hiratsuka = Character("Shizuka Hiratsuka", kind=female, image="hiratsuka")
define komachi = Character("Komachi Hikigaya", kind=female, image="komachi")
define saki = Character("Saki Kawasaki", kind=female, image="saki")
define keika = Character("Kyoka Kawasaki", kind=female, image="keika")
define haruno = Character("Haruno Yukinoshita", kind=female, image="haruno")
define yumiko = Character("Yumiko Miura", kind=female, image="yumiko")
define ebina = Character("Hina Ebina", kind=female, image="ebina")
define meguri = Character("Meguri Shiromeguri", kind=female, image="meguri")
define kaori = Character("Kaori Orimoto", kind=female, image="kaori")
