from BaseClasses import Item
from BaseClasses import ItemClassification as IC
from typing import NamedTuple, Dict, Optional, TYPE_CHECKING


class ItemData(NamedTuple):
    code: int
    classification: IC
    ram_addr: Optional[int] = None
    bit_position: Optional[int] = None


class CelDamageItem(Item):
    game: str = "Cel Damage"


cd_base_id = 7510000

item_table: Dict[str, ItemData] = {
    "Violet"                           : ItemData(cd_base_id + 1, IC.progression, 0x802be587, 0),
    "B.T. Bruno"                       : ItemData(cd_base_id + 2, IC.progression, 0x802be587, 1),
    "Sinder"                           : ItemData(cd_base_id + 3, IC.progression, 0x802be587, 2),
    "Dominique"                        : ItemData(cd_base_id + 4, IC.progression, 0x802be587, 3),
    "Fowl Mouth"                       : ItemData(cd_base_id + 5, IC.progression, 0x802be587, 4),
    "Flemming"                         : ItemData(cd_base_id + 6, IC.progression, 0x802be587, 5),
    "Whack Angus"                      : ItemData(cd_base_id + 7, IC.progression, 0x802be587, 6),
    "T. Wrecks"                        : ItemData(cd_base_id + 8, IC.progression, 0x802be587, 7),
    "Count Earl"                       : ItemData(cd_base_id + 9, IC.progression, 0x802be586, 0),
    "Brian the Brain"                  : ItemData(cd_base_id + 10, IC.progression, 0x802be586, 1),
    "Mortar"                           : ItemData(cd_base_id + 11, IC.useful, 0x802c548f, 0),
    "Axe"                              : ItemData(cd_base_id + 12, IC.useful, 0x802c548f, 2),
    "Bat"                              : ItemData(cd_base_id + 13, IC.useful, 0x802c548f, 3),
    "Grenade"                          : ItemData(cd_base_id + 14, IC.useful, 0x802c548f, 4),
    "Boxing Gloves"                    : ItemData(cd_base_id + 15, IC.useful, 0x802c548f, 5),
    "Broadside Cannons"                : ItemData(cd_base_id + 16, IC.useful, 0x802c548f, 6),
    "Chain Gun"                        : ItemData(cd_base_id + 17, IC.useful, 0x802c548f, 7),
    "Chainsaw"                         : ItemData(cd_base_id + 18, IC.useful, 0x802c548e, 0),
    "Cluster Bombs"                    : ItemData(cd_base_id + 19, IC.useful, 0x802c548e, 1),
    "Dynamite Crossbow"                : ItemData(cd_base_id + 20, IC.useful, 0x802c548e, 2),
    "Woodchipper"                      : ItemData(cd_base_id + 21, IC.useful, 0x802c548e, 3),
    "Vacuum"                           : ItemData(cd_base_id + 22, IC.useful, 0x802c548e, 4),
    "Freeze Ray"                       : ItemData(cd_base_id + 23, IC.useful, 0x802c548e, 6),
    "Hammer"                           : ItemData(cd_base_id + 24, IC.useful, 0x802c548e, 7),
    "Harpoon"                          : ItemData(cd_base_id + 25, IC.useful, 0x802c548d, 0),
    "Gunship"                          : ItemData(cd_base_id + 26, IC.useful, 0x802c548d, 1),
    "Cleavers"                         : ItemData(cd_base_id + 27, IC.useful, 0x802c548d, 3),
    "Buzz Saw"                         : ItemData(cd_base_id + 28, IC.useful, 0x802c548d, 5),
    "Nuclear Mine"                     : ItemData(cd_base_id + 29, IC.useful, 0x802c548d, 6),
    "Personal Weapon"                  : ItemData(cd_base_id + 30, IC.useful, 0x802c548d, 7),
    "Portable Hole"                    : ItemData(cd_base_id + 31, IC.useful, 0x802c548c, 0),
    "Rocket Booster"                   : ItemData(cd_base_id + 32, IC.useful, 0x802c548c, 1),
    "Seeking Missile"                  : ItemData(cd_base_id + 33, IC.useful, 0x802c548c, 2),
    "Shrink Ray"                       : ItemData(cd_base_id + 34, IC.useful, 0x802c548c, 3),
    "Tommy Gun"                        : ItemData(cd_base_id + 35, IC.useful, 0x802c548c, 4),
    "Spring"                           : ItemData(cd_base_id + 36, IC.useful, 0x802c548c, 5),
    "Laser"                            : ItemData(cd_base_id + 37, IC.useful, 0x802c548c, 7),
    "Wild Wooly West Smack Arena"      : ItemData(cd_base_id + 38, IC.progression, 0x802c549b, 0),
    "Wild Wooly West Race Arena"       : ItemData(cd_base_id + 39, IC.progression, 0x802c5497, 0),
    "Wild Wooly West Flag Arena"       : ItemData(cd_base_id + 40, IC.progression, 0x802c549f, 0),
    "Death Valley Smack Arena"         : ItemData(cd_base_id + 41, IC.progression, 0x802c549b, 1),
    "Death Valley Race Arena"          : ItemData(cd_base_id + 42, IC.progression, 0x802c5497, 1),
    "Death Valley Flag Arena"          : ItemData(cd_base_id + 43, IC.progression, 0x802c549f, 1),
    "Mesa Madness Smack Arena"         : ItemData(cd_base_id + 44, IC.progression, 0x802c549b, 2),
    "Mesa Madness Race Arena"          : ItemData(cd_base_id + 45, IC.progression, 0x802c5497, 2),
    "Mesa Madness Flag Arena"          : ItemData(cd_base_id + 46, IC.progression, 0x802c549f, 2),
    "Swamp Stomp Smack Arena"          : ItemData(cd_base_id + 47, IC.progression, 0x802c549a, 0),
    "Swamp Stomp Race Arena"           : ItemData(cd_base_id + 48, IC.progression, 0x802c5496, 0),
    "Swamp Stomp Flag Arena"           : ItemData(cd_base_id + 49, IC.progression, 0x802c549e, 0),
    "Temple of Boom Smack Arena"       : ItemData(cd_base_id + 50, IC.progression, 0x802c549a, 1),
    "Temple of Boom Race Arena"        : ItemData(cd_base_id + 51, IC.progression, 0x802c5496, 1),
    "Temple of Boom Flag Arena"        : ItemData(cd_base_id + 52, IC.progression, 0x802c549e, 1),
    "Shmoe vs. the Volcano Smack Arena": ItemData(cd_base_id + 53, IC.progression, 0x802c549a, 2),
    "Shmoe vs. the Volcano Race Arena" : ItemData(cd_base_id + 54, IC.progression, 0x802c5496, 2),
    "Shmoe vs. the Volcano Flag Arena" : ItemData(cd_base_id + 55, IC.progression, 0x802c549e, 2),
    "Monster Mosh Smack Arena"         : ItemData(cd_base_id + 56, IC.progression, 0x802c5499, 0),
    "Monster Mosh Race Arena"          : ItemData(cd_base_id + 57, IC.progression, 0x802c5495, 0),
    "Monster Mosh Flag Arena"          : ItemData(cd_base_id + 58, IC.progression, 0x802c549d, 0),
    "Count's Castle Smack Arena"       : ItemData(cd_base_id + 59, IC.progression, 0x802c5499, 1),
    "Count's Castle Race Arena"        : ItemData(cd_base_id + 60, IC.progression, 0x802c5495, 1),
    "Count's Castle Flag Arena"        : ItemData(cd_base_id + 61, IC.progression, 0x802c549d, 1),
    "Bohemian Rhapsody Smack Arena"    : ItemData(cd_base_id + 62, IC.progression, 0x802c5499, 2),
    "Bohemian Rhapsody Race Arena"     : ItemData(cd_base_id + 63, IC.progression, 0x802c5495, 2),
    "Bohemian Rhapsody Flag Arena"     : ItemData(cd_base_id + 64, IC.progression, 0x802c549d, 2),
    "Babbling 5 Smack Arena"           : ItemData(cd_base_id + 65, IC.progression, 0x802c5498, 0),
    "Babbling 5 Race Arena"            : ItemData(cd_base_id + 66, IC.progression, 0x802c5494, 0),
    "Babbling 5 Flag Arena"            : ItemData(cd_base_id + 67, IC.progression, 0x802c549c, 0),
    "Lunarcy Smack Arena"              : ItemData(cd_base_id + 68, IC.progression, 0x802c5498, 1),
    "Lunarcy Race Arena"               : ItemData(cd_base_id + 69, IC.progression, 0x802c5494, 1),
    "Lunarcy Flag Arena"               : ItemData(cd_base_id + 70, IC.progression, 0x802c549c, 1),
    "Shooting Stars Smack Arena"       : ItemData(cd_base_id + 71, IC.progression, 0x802c5498, 2),
    "Shooting Stars Race Arena"        : ItemData(cd_base_id + 72, IC.progression, 0x802c5494, 2),
    "Shooting Stars Flag Arena"        : ItemData(cd_base_id + 73, IC.progression, 0x802c549c, 2),
    "Progressive Lap Reducer"          : ItemData(cd_base_id + 74, IC.useful, 0x802c547c, 0),
    "Progressive Smack Reducer"        : ItemData(cd_base_id + 75, IC.useful, 0x802c5480, 0),
    "Progressive AI Difficulty Reducer": ItemData(cd_base_id + 76, IC.useful, 0x802BE570, 0),
    "BOOM!"                            : ItemData(cd_base_id + 77, IC.filler),
    "Render Mode Swap"                 : ItemData(cd_base_id + 78, IC.filler)
}

WEAPONS = [
    name
    for name, data in item_table.items()
    if cd_base_id + 11 <= data.code <= cd_base_id + 37
]

ARENAS = [
    name
    for name, data in item_table.items()
    if cd_base_id + 38 <= data.code <= cd_base_id + 73
]

# SMACK_START = 1000
# SMACK_MINIMUM = 100
# SMACK_REDUCTION = 50

# LAP_START = 40
# LAP_MINIMUM = 2
# LAP_REDUCTION = 1



item_id_to_name: Dict[int, str] = {
    data.code: item_name for item_name, data in item_table.items() if data.code
}

item_name_to_id: Dict[str, int] = {
    item_name: data.code for item_name, data in item_table.items() if data.code
}

def create_all_items(world):
    from .locations import CHARACTERS

    repeatable_items = {
        "Progressive Lap Reducer",
        "Progressive Smack Reducer",
        "Progressive AI Difficulty Reducer",
        "Render Mode Swap",
        "BOOM!"
    }

    starting_index = world.options.starting_char.value

    if starting_index == 10:
        starting_character = world.random.choice(CHARACTERS)
    elif 0 <= starting_index < len(CHARACTERS):
        starting_character = CHARACTERS[starting_index]
    else:
        raise ValueError(
            "Vanilla starting characters not implemented yet."
        )

    starting_weapon = world.random.choice(WEAPONS)

    starting_items = {
        starting_character,
        starting_weapon
    }

    if world.options.level_access.value == 1:
        starting_arena = world.random.choice(ARENAS)
        starting_items.add(starting_arena)
    else:
        starting_arena = "Vanilla Starting Arenas"

    world.starting_character = starting_character
    world.starting_arena = starting_arena
    world.starting_weapon = starting_weapon



    for name in sorted(starting_items):
        world.multiworld.push_precollected(
            world.create_item(name)
        )

    item_pool = [
        world.create_item(name)
        for name in item_table

        if name not in repeatable_items
        and name not in starting_items
        and (
            world.options.level_access.value == 1
            or name not in ARENAS
        )   
    ]

    for _ in range(world.options.smack_reducer_count.value):

        item_pool.append(
            world.create_item("Progressive Smack Reducer")
        )

    for _ in range(world.options.lap_reducer_count.value):

        item_pool.append(
            world.create_item("Progressive Lap Reducer")
        )
        
    for _ in range(2):
        item_pool.append(
            world.create_item(
                "Progressive AI Difficulty Reducer"
            )
        )

    location_count = len(
        world.multiworld.get_unfilled_locations(world.player)
    )

    filler_count = location_count - len(item_pool)

    if filler_count < 0:
        raise ValueError(
            f"Too many items: {len(item_pool)} items "
            f"for {location_count} locations."
        )

    for _ in range(filler_count):
        item_pool.append(world.create_filler())

    world.multiworld.itempool += item_pool
    # startingChar = world.options.starting_char.value
    # itemPool: list[Item] = []

    # REPEATABLE_ITEMS = [
    #     "Progressive Lap Reducer",
    #     "Progressive Smack Reducer"
    # ]

    # for name in item_table:
    #     if name in REPEATABLE_ITEMS:
    #         continue

    #     if name == startingChar:
    #         continue

    # itemPool.append(world.create_item(name))

    # numberOfItems = len(itemPool)

    # numberOfUnfilledLocations = len(world.multiworld.get_unfilled_locations(world.player))

    # neededNumberOfFillerItems = numberOfUnfilledLocations - numberOfItems

    # for _ in range(neededNumberOfFillerItems):
    #     itemPool.append(world.create_filler())




    
    # characters = [
    #     "Violet",
    #     "B.T. Bruno",
    #     "Sinder", 
    #     "Dominique",
    #     "Fowl Mouth",
    #     "Flemming", 
    #     "Whack Angus",
    #     "T. Wrecks",
    #     "Count Earl",
    #     "Brian the Brain"
    # ]

    # if startingChar < len(characters):
    #     startingChar = characters[startingChar]

       
    #     itemPool = [
    #         world.create_item(name)
    #         for name, data in item_table.items()
    #         if not (data.classification & IC.filler)
    #         and name != startingChar
    #     ]

    #     world.push_precollected(
    #         world.create_item(startingChar)
    #     )

    # world.multiworld.itempool += itemPool

    