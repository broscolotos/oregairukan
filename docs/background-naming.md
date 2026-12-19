# Showing a background, event picture or ending card

```renpy
scene bg hachiman_room evening with dissolve
show ev chocolate_making c
show ending hachiman
```

| Image | Meaning | Example |
|---|---|---|
| `bg <place> <time>` | A background | `bg clubroom day` |
| `ev <name> <letter>` | An event picture (CG) | `ev yui_valentine c` |
| `ending <name>` | An end-of-game card, one per character | `ending yukino` |
| `logo <name>` | A company logo | `logo mages` |
| `notice <name>` | A system placeholder screen | `notice under_construction` |

A place keeps one name for all its lighting. `time` is `day`, `evening` or `night`, plus `cloudy` for `clubroom` and `night_curtains` for `hikigaya_kitchen`. Not every place has every time. The letters of an event are small variants of one picture (a different expression or pose), so they stay as `a`, `b`, `c`...

The images are defined in `game/images/scenery.rpy`. Never edit that file or move the images by hand.

## Places

`sky`, `clubroom`, `classroom`, `school_hallway`, `school_entrance`, `school_road`, `staff_room`, `school_ground`, `student_council_room`, `tennis_court`, `hachiman_room`, `hikigaya_kitchen`, `komachi_room`, `hikigaya_house`, `chiba_station`, `theme_park_station`, `train`, `shopping_arcade`, `restaurant_booth`, `restaurant_hall`, `park`, `living_room`, `school_rooftop`, `residential_street`, `shoe_lockers`, `chamber_of_commerce`, `meeting_room`, `theme_park_street`, `theme_park_terrace`, `theme_park_shop`, `food_court`, `hot_spring`, `gymnasium`, `event_stage`, `event_stage_close`, `karaoke_room`, `wedding_chapel`, `city_street`, `valentine_display`, `cooking_room`, `shop_exterior`, `family_restaurant`, `harbor_night`, `aquarium_restaurant`, `food_counter`, `apartment_bedroom`, `plant_shop`, `climbing_gym`, `zoo_path`, `nursery_room`, `library`, `darts_corner`, `infirmary`, `station_plaza`, `lobby`, `clothing_shop`, `cherry_blossom_street`, `wedding_room`.

The full table, with the original file number of each place and event, is `extras/scripts/names/bg.toml`. Every name was chosen by looking at the image, so a place can be mislabelled (for example `clubroom` and `student_council_room`). Fix a name in that file and run the command below.

## Where the files are

```
game/images/bg/<place>/<time>.webp
game/images/ev/<name>/<letter>.webp
game/images/ending/<name>.webp
game/images/logo/<name>.webp
game/images/notice/<name>.webp
```

Generated from the original names (`bg12a.webp`, `ev13c.webp`, `ec_01.webp`, ...) by `extras/scripts/kan_bg.py`, using `extras/scripts/names/bg.toml`. To rename a place or event, edit the table and run:

```
python3 extras/scripts/kan_bg.py apply
```

`kan_bg.py name bg12a` prints the new name of an original file. The originals stay in `.omp/fixtures/bg`. 263 of the 293 originals are in `game/images`: every background and event picture a story scene uses, plus the logos, notices and ending cards. The other 30 are used by no scene and were left out. To add one, copy it from `.omp/fixtures/bg` into `game/images/bg` and run `apply`.
