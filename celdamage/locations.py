from BaseClasses import Location, ItemClassification
from . import items
from typing import TYPE_CHECKING, Dict

# if TYPE_CHECKING:
#     from . import CelDamageWorld

locationint = 100

location_name_to_id = {}
CHARACTERS = ["Violet","B.T. Bruno","Sinder","Dominique","Fowl Mouth","Flemming","Whack Angus","T. Wrecks","Count Earl","Brian the Brain"]
MAPS = ["Wild Wooly West Smack Arena", "Wild Wooly West Race Arena", "Wild Wooly West Flag Arena", "Death Valley Smack Arena", "Death Valley Race Arena", "Death Valley Flag Arena", "Mesa Madness Smack Arena", "Mesa Madness Race Arena", "Mesa Madness Flag Arena", "Swamp Stomp Smack Arena", "Swamp Stomp Race Arena", "Swamp Stomp Flag Arena", "Temple of Boom Smack Arena", "Temple of Boom Race Arena", "Temple of Boom Flag Arena", "Shmoe vs. the Volcano Smack Arena", "Shmoe vs. the Volcano Race Arena", "Shmoe vs. the Volcano Flag Arena", "Monster Mosh Smack Arena", "Monster Mosh Race Arena", "Monster Mosh Flag Arena", "Count's Castle Smack Arena", "Count's Castle Race Arena", "Count's Castle Flag Arena", "Bohemian Rhapsody Smack Arena", "Bohemian Rhapsody Race Arena", "Bohemian Rhapsody Flag Arena", "Babbling 5 Smack Arena", "Babbling 5 Race Arena", "Babbling 5 Flag Arena", "Lunarcy Smack Arena", "Lunarcy Race Arena", "Lunarcy Flag Arena", "Shooting Stars Smack Arena", "Shooting Stars Race Arena", "Shooting Stars Flag Arena"]
x = 1

ARENA_WEAPON_UNLOCKS = {
    "Axe Unlock (Win in Wild Wooly West)":
        "Wild Wooly West",
    "Chain Gun Unlock (Win in Wild Wooly West)":
        "Wild Wooly West",
    "Buzz Saw Unlock (Win in Death Valley)":
        "Death Valley",
    "Baseball Bat Unlock (Win in Babbling 5)":
        "Babbling 5",
    "Boxing Gloves Unlock (Win in Swamp Stomp)":
        "Swamp Stomp",
    "Broadside Cannons Unlock (Win in Temple of Boom)":
        "Temple of Boom",
    "Chainsaw Unlock (Win in Monster Mosh)":
        "Monster Mosh",
    "Cluster Bomb Unlock (Win in Mesa Madness)":
        "Mesa Madness",
    "Freeze Ray Unlock (Win in Monster Mosh)":
        "Monster Mosh",
    "Grenade Unlock (Win in Babbling 5)":
        "Babbling 5",
    "Gunship Unlock (Win in Bohemian Rhapsody)":
        "Bohemian Rhapsody",
    "Harpoon Unlock (Win in Swamp Stomp)":
        "Swamp Stomp",
    "Portable Hole Unlock (Win in Shmoe vs. The Volcano)":
        "Shmoe vs. the Volcano",
    "Rocket Booster Unlock (Win in Lunarcy)":
        "Lunarcy",
    "Spring Unlock (Win in Count's Castle)":
        "Count's Castle",
    "Vacuum Unlock (Win in Shooting Stars)":
        "Shooting Stars"
}

CHARACTER_WEAPONS: Dict[str, str] = {
    "Violet": "Mortar",
    "B.T. Bruno": "Hammer",
    "Sinder": "Woodchipper",
    "Dominique": "Dynamite Crossbow",
    "Fowl Mouth": "Tommy Gun",
    "Flemming": "Laser",
    "Whack Angus": "Cleavers",
    "T. Wrecks": "Shrink Ray",
    "Count Earl": "Seeking Missile",
    "Brian the Brain": "Nuclear Mine"
}

CHARACTER_UNLOCKS = {
    f"{weapon} Unlock (Win Any Arena With {character})": character
    for character, weapon in CHARACTER_WEAPONS.items()
}

GATE_RELAY_UNLOCK_LOCATIONS = [
    "Gate Relay Mode Unlock",
    "Wild Wooly West Gate Relay Unlock",
    "Swamp Stomp Gate Relay Unlock",
    "Monster Mosh Gate Relay Unlock",
    "Babbling 5 Gate Relay Unlock"
]


FLAG_RALLY_UNLOCK_LOCATIONS = [
    "Flag Rally Mode Unlock",
    "Wild Wooly West Flag Rally Unlock",
    "Swamp Stomp Flag Rally Unlock",
    "Monster Mosh Flag Rally Unlock",
    "Babbling 5 Flag Rally Unlock"
]


ENVIRONMENT_ARENAS = {
    "Desert": [
        "Wild Wooly West",
        "Death Valley",
        "Mesa Madness"
    ],

    "Jungle": [
        "Swamp Stomp",
        "Temple of Boom",
        "Shmoe vs. the Volcano"
    ],

    "Cave": [
        "Monster Mosh",
        "Count's Castle",
        "Bohemian Rhapsody"
    ],

    "Space": [
        "Babbling 5",
        "Lunarcy",
        "Shooting Stars"
    ]
}


MODE_NAMES = {
    "Smack": "Smack Attack",
    "Race": "Gate Relay",
    "Flag": "Flag Rally"
}


ENVIRONMENT_COMPLETIONS = {
    f"Complete All {environment} {mode_name} Arenas": [
        f"{arena} {mode} Arena"
        for arena in arenas
    ]

    for environment, arenas in ENVIRONMENT_ARENAS.items()
    for mode, mode_name in MODE_NAMES.items()
}

for y in MAPS:
    location_name_to_id["Beat " + y] = locationint + x
    x = x + 1
for a in CHARACTERS:
    for b in MAPS:
        tempLocationName = "Beat " + b + " With " + a
        location_name_to_id[tempLocationName] = locationint + x
        x = x + 1

for a in CHARACTERS:
    tempLocationName = "Beat All Arenas With " + a
    location_name_to_id[tempLocationName] = locationint + x
    x = x + 1
for name in ARENA_WEAPON_UNLOCKS:
    location_name_to_id[name] = locationint + x
    x += 1
additional_locations = (
    list(CHARACTER_UNLOCKS)
    + GATE_RELAY_UNLOCK_LOCATIONS
    + FLAG_RALLY_UNLOCK_LOCATIONS
    + list(ENVIRONMENT_COMPLETIONS)
)

for location_name in additional_locations:

    location_name_to_id[location_name] = locationint + x
    x += 1

location_id_to_name = {
    location_id: location_name
    for location_name, location_id in location_name_to_id.items()
}




class CelDamageLocation(Location):
    game = "Cel Damage"

def get_arena_variants(arena_name: str) -> list[str]:

    return [
        f"{arena_name} Smack Arena",
        f"{arena_name} Race Arena",
        f"{arena_name} Flag Arena"
    ]

def get_location_names_with_ids(location_names: list[str]) -> dict[str, int | None]:
    return {location_name: location_name_to_id[location_name] for location_name in location_names}


def create_all_locations(world):
    
    create_regular_locations(world)
    create_weapon_unlock_locations(world)
    create_events(world)
    create_character_unlock_locations(world)
    create_mode_unlock_locations(world)
    create_environment_completion_locations(world)

def create_regular_locations(world):

    for arena in MAPS:
        region = world.get_region(arena)

        region.add_locations(
            get_location_names_with_ids([
                f"Beat {arena}"
            ]),
            location_type=CelDamageLocation
        )

        if world.options.charactersanity.value:
            for character in CHARACTERS:
                name = f"Beat {arena} With {character}"

                region.add_locations(
                    get_location_names_with_ids([name]),
                    location_type=CelDamageLocation
                )

                world.get_location(name).access_rule = (
                    lambda state, char=character:
                    state.has(char, world.player)
                )

    
def create_weapon_unlock_locations(world):

    region = world.get_region("Menu")

    for location_name, arena_name in ARENA_WEAPON_UNLOCKS.items():

        region.add_locations(
            get_location_names_with_ids([location_name]),
            location_type=CelDamageLocation
        )

        required_locations = [
            world.get_location(f"Beat {arena}")
            for arena in get_arena_variants(arena_name)
        ]

        world.get_location(location_name).access_rule = (
            lambda state, locations=required_locations:

            any(
                location.can_reach(state)
                for location in locations
            )
        )
def create_character_unlock_locations(world):

    region = world.get_region("Menu")

    arena_locations = [
        world.get_location(f"Beat {arena}")
        for arena in MAPS
    ]

    for location_name, character in CHARACTER_UNLOCKS.items():

        region.add_locations(
            get_location_names_with_ids([location_name]),
            location_type=CelDamageLocation
        )

        world.get_location(location_name).access_rule = (
            lambda state, char=character:

            state.has(char, world.player)

            and any(
                location.can_reach(state)
                for location in arena_locations
            )
        )
def create_mode_unlock_locations(world):

    region = world.get_region("Menu")

    smack_locations = [
        world.get_location(f"Beat {arena}")
        for arena in MAPS
        if arena.endswith("Smack Arena")
    ]

    smack_race_locations = [
        world.get_location(f"Beat {arena}")
        for arena in MAPS
        if (
            arena.endswith("Smack Arena")
            or arena.endswith("Race Arena")
        )
    ]

    # Gate Relay unlocks.
    for location_name in GATE_RELAY_UNLOCK_LOCATIONS:

        region.add_locations(
            get_location_names_with_ids([location_name]),
            location_type=CelDamageLocation
        )

        world.get_location(location_name).access_rule = (
            lambda state:

            any(
                location.can_reach(state)
                for location in smack_locations
            )
        )

    # Flag Rally unlocks.
    for location_name in FLAG_RALLY_UNLOCK_LOCATIONS:

        region.add_locations(
            get_location_names_with_ids([location_name]),
            location_type=CelDamageLocation
        )

        world.get_location(location_name).access_rule = (
            lambda state:

            sum(
                location.can_reach(state)
                for location in smack_race_locations
            ) >= 4
        )
def create_environment_completion_locations(world):

    region = world.get_region("Menu")

    for location_name, arenas in ENVIRONMENT_COMPLETIONS.items():

        region.add_locations(
            get_location_names_with_ids([location_name]),
            location_type=CelDamageLocation
        )

        required_locations = [
            world.get_location(f"Beat {arena}")
            for arena in arenas
        ]

        world.get_location(location_name).access_rule = (
            lambda state, locations=required_locations:

            all(
                location.can_reach(state)
                for location in locations
            )
        )
#     ds1smack = world.get_region("Wild Wooly West Smack Arena")
#     ds1race = world.get_region("Wild Wooly West Race Arena")
#     ds1flag = world.get_region("Wild Wooly West Flag Arena")

#     ds2smack = world.get_region("Death Valley Smack Arena")
#     ds2race = world.get_region("Death Valley Race Arena")
#     ds2flag = world.get_region("Death Valley Flag Arena")

#     ds3smack = world.get_region("Mesa Madness Smack Arena")
#     ds3race = world.get_region("Mesa Madness Race Arena")
#     ds3flag = world.get_region("Mesa Madness Flag Arena")

#     jg1smack = world.get_region("Swamp Stomp Smack Arena")
#     jg1race = world.get_region("Swamp Stomp Race Arena")
#     jg1flag = world.get_region("Swamp Stomp Flag Arena")

#     jg2smack = world.get_region("Temple of Boom Smack Arena")
#     jg2race = world.get_region("Temple of Boom Race Arena")
#     jg2flag = world.get_region("Temple of Boom Flag Arena")

#     jg3smack = world.get_region("Shmoe vs. the Volcano Smack Arena")
#     jg3race = world.get_region("Shmoe vs. the Volcano Race Arena")
#     jg3flag = world.get_region("Shmoe vs. the Volcano Flag Arena")

#     tr1smack = world.get_region("Monster Mosh Smack Arena")
#     tr1race = world.get_region("Monster Mosh Race Arena")
#     tr1flag = world.get_region("Monster Mosh Flag Arena")

#     tr2smack = world.get_region("Count's Castle Smack Arena")
#     tr2race = world.get_region("Count's Castle Race Arena")
#     tr2flag = world.get_region("Count's Castle Flag Arena")

#     tr3smack = world.get_region("Bohemian Rhapsody Smack Arena")
#     tr3race = world.get_region("Bohemian Rhapsody Race Arena")
#     tr3flag = world.get_region("Bohemian Rhapsody Flag Arena")

#     sp1smack = world.get_region("Babbling 5 Smack Arena")
#     sp1race = world.get_region("Babbling 5 Race Arena")
#     sp1flag = world.get_region("Babbling 5 Flag Arena")

#     sp2smack = world.get_region("Lunarcy Smack Arena")
#     sp2race = world.get_region("Lunarcy Race Arena")
#     sp2flag = world.get_region("Lunarcy Flag Arena")

#     sp3smack = world.get_region("Shooting Stars Smack Arena")
#     sp3race = world.get_region("Shooting Stars Race Arena")
#     sp3flag = world.get_region("Shooting Stars Flag Arena")

#     violet = world.get_region("Violet")
#     bruno = world.get_region("B.T. Bruno")
#     sinder = world.get_region("Sinder")
#     dominique = world.get_region("Dominique")
#     fowlMouth = world.get_region("Fowl Mouth")
#     flemming = world.get_region("Flemming")
#     whangus = world.get_region("Whack Angus")
#     twrecks = world.get_region("T. Wrecks")
#     earl = world.get_region("Count Earl")
#     brain = world.get_region("Brian the Brain")






#     #LEVEL REGIONS
#     temp = ["Beat Wild Wooly West Smack Arena"]
#     for x in CHARACTERS:
#         temp.append("Beat Wild Wooly West Smack Arena With " + x)

#     tempLocations = get_location_names_with_ids(
#         temp
#     )
#     ds1smack.add_locations(tempLocations)

#     temp = ["Beat Wild Wooly West Race Arena"]
#     for x in CHARACTERS:
#         temp.append("Beat Wild Wooly West Race Arena With " + x)
#     tempLocations = get_location_names_with_ids(
#         temp
#     )
#     ds1race.add_locations(tempLocations)

#     temp = ["Beat Wild Wooly West Flag Arena"]
#     for x in CHARACTERS:
#         temp.append("Beat Wild Wooly West Flag Arena With " + x)
#     tempLocations = get_location_names_with_ids(
#         temp
#     )
#     ds1flag.add_locations(tempLocations)

#     temp = ["Beat Death Valley Smack Arena"]
#     for x in CHARACTERS:
#         temp.append("Beat Death Valley Smack Arena With " + x)
#     tempLocations = get_location_names_with_ids(
#         temp
#     )
#     ds2smack.add_locations(tempLocations)

#     temp = ["Beat Death Valley Race Arena"]
#     for x in CHARACTERS:
#         temp.append("Beat Death Valley Race Arena With " + x)
#     tempLocations = get_location_names_with_ids(
#         temp
#     )
#     ds2race.add_locations(tempLocations)

#     temp = ["Beat Death Valley Flag Arena"]
#     for x in CHARACTERS:
#         temp.append("Beat Death Valley Flag Arena With " + x)
#     tempLocations = get_location_names_with_ids(
#         temp
#     )
#     ds2flag.add_locations(tempLocations)
    
#     temp = ["Beat Mesa Madness Smack Arena"]
#     for x in CHARACTERS:
#         temp.append("Beat Mesa Madness Smack Arena With " + x)
#     tempLocations = get_location_names_with_ids(
#         temp
#     )
#     ds3smack.add_locations(tempLocations)
    
#     temp = ["Beat Mesa Madness Race Arena"]
#     for x in CHARACTERS:
#         temp.append("Beat Mesa Madness Race Arena With " + x)
#     tempLocations = get_location_names_with_ids(
#         temp
#     )
#     ds3race.add_locations(tempLocations)
    
#     temp = ["Beat Mesa Madness Flag Arena"]
#     for x in CHARACTERS:
#         temp.append("Beat Mesa Madness Flag Arena With " + x)
#     tempLocations = get_location_names_with_ids(
#         temp
#     )
#     ds3flag.add_locations(tempLocations)
    
#     temp = ["Beat Swamp Stomp Smack Arena"]
#     for x in CHARACTERS:
#         temp.append("Beat Swamp Stomp Smack Arena With " + x)
#     tempLocations = get_location_names_with_ids(
#         temp
#     )
#     jg1smack.add_locations(tempLocations)
    
#     temp = ["Beat Swamp Stomp Race Arena"]
#     for x in CHARACTERS:
#         temp.append("Beat Swamp Stomp Race Arena With " + x)
#     tempLocations = get_location_names_with_ids(
#         temp
#     )
#     jg1race.add_locations(tempLocations)
    
#     temp = ["Beat Swamp Stomp Flag Arena"]
#     for x in CHARACTERS:
#         temp.append("Beat Swamp Stomp Flag Arena With " + x)
#     tempLocations = get_location_names_with_ids(
#         temp
#     )
#     jg1flag.add_locations(tempLocations)
    
#     temp = ["Beat Temple of Boom Smack Arena"]
#     for x in CHARACTERS:
#         temp.append("Beat Temple of Boom Smack Arena With " + x)
#     tempLocations = get_location_names_with_ids(
#         temp
#     )
#     jg2smack.add_locations(tempLocations)
    
#     temp = ["Beat Temple of Boom Race Arena"]
#     for x in CHARACTERS:
#         temp.append("Beat Temple of Boom Race Arena With " + x)
#     tempLocations = get_location_names_with_ids(
#         temp
#     )
#     jg2race.add_locations(tempLocations)
    
#     temp = ["Beat Temple of Boom Flag Arena"]
#     for x in CHARACTERS:
#         temp.append("Beat Temple of Boom Flag Arena With " + x)
#     tempLocations = get_location_names_with_ids(
#         temp
#     )
#     jg2flag.add_locations(tempLocations)

#     temp = ["Beat Shmoe vs. the Volcano Smack Arena"]
#     for x in CHARACTERS:
#         temp.append("Beat Shmoe vs. the Volcano Smack Arena With " + x)
#     tempLocations = get_location_names_with_ids(
#         temp
#     )
#     jg3smack.add_locations(tempLocations)
    
#     temp = ["Beat Shmoe vs. the Volcano Race Arena"]
#     for x in CHARACTERS:
#         temp.append("Beat Shmoe vs. the Volcano Race Arena With " + x)
#     tempLocations = get_location_names_with_ids(
#         temp
#     )
#     jg3race.add_locations(tempLocations)
    
#     temp = ["Beat Shmoe vs. the Volcano Flag Arena"]
#     for x in CHARACTERS:
#         temp.append("Beat Shmoe vs. the Volcano Flag Arena With " + x)
#     tempLocations = get_location_names_with_ids(
#         temp
#     )
#     jg3flag.add_locations(tempLocations)

#     temp = ["Beat Monster Mosh Smack Arena"]
#     for x in CHARACTERS:
#         temp.append("Beat Monster Mosh Smack Arena With " + x)
#     tempLocations = get_location_names_with_ids(
#         temp
#     )
#     tr1smack.add_locations(tempLocations)
    
#     temp = ["Beat Monster Mosh Race Arena"]
#     for x in CHARACTERS:
#         temp.append("Beat Monster Mosh Race Arena With " + x)
#     tempLocations = get_location_names_with_ids(
#         temp
#     )
#     tr1race.add_locations(tempLocations)

#     temp = ["Beat Monster Mosh Flag Arena"]
#     for x in CHARACTERS:
#         temp.append("Beat Monster Mosh Flag Arena With " + x)
#     tempLocations = get_location_names_with_ids(
#         temp
#     )
#     tr1flag.add_locations(tempLocations)

#     temp = ["Beat Count's Castle Smack Arena"]
#     for x in CHARACTERS:
#         temp.append("Beat Count's Castle Smack Arena With " + x)
#     tempLocations = get_location_names_with_ids(
#         temp
#     )
#     tr2smack.add_locations(tempLocations)

#     temp = ["Beat Count's Castle Race Arena"]
#     for x in CHARACTERS:
#         temp.append("Beat Count's Castle Race Arena With " + x)
#     tempLocations = get_location_names_with_ids(
#         temp
#     )
#     tr2race.add_locations(tempLocations)

#     temp = ["Beat Count's Castle Flag Arena"]
#     for x in CHARACTERS:
#         temp.append("Beat Count's Castle Flag Arena With " + x)
#     tempLocations = get_location_names_with_ids(
#         temp
#     )
#     tr2flag.add_locations(tempLocations)

#     temp = ["Beat Bohemian Rhapsody Smack Arena"]
#     for x in CHARACTERS:
#         temp.append("Beat Bohemian Rhapsody Smack Arena With " + x)
#     tempLocations = get_location_names_with_ids(
#         temp
#     )
#     tr3smack.add_locations(tempLocations)

#     temp = ["Beat Bohemian Rhapsody Race Arena"]
#     for x in CHARACTERS:
#         temp.append("Beat Bohemian Rhapsody Race Arena With " + x)
#     tempLocations = get_location_names_with_ids(
#         temp
#     )
#     tr3race.add_locations(tempLocations)

#     temp = ["Beat Bohemian Rhapsody Flag Arena"]
#     for x in CHARACTERS:
#         temp.append("Beat Bohemian Rhapsody Flag Arena With " + x)
#     tempLocations = get_location_names_with_ids(
#         temp
#     )
#     tr3flag.add_locations(tempLocations)

#     temp = ["Beat Babbling 5 Smack Arena"]
#     for x in CHARACTERS:
#         temp.append("Beat Babbling 5 Smack Arena With " + x)
#     tempLocations = get_location_names_with_ids(
#         temp
#     )
#     sp1smack.add_locations(tempLocations)

#     temp = ["Beat Babbling 5 Race Arena"]
#     for x in CHARACTERS:
#         temp.append("Beat Babbling 5 Race Arena With " + x)
#     tempLocations = get_location_names_with_ids(
#         temp
#     )
#     sp1race.add_locations(tempLocations)

#     temp = ["Beat Babbling 5 Flag Arena"]
#     for x in CHARACTERS:
#         temp.append("Beat Babbling 5 Flag Arena With " + x)
#     tempLocations = get_location_names_with_ids(
#         temp
#     )
#     sp1flag.add_locations(tempLocations)

#     temp = ["Beat Lunarcy Smack Arena"]
#     for x in CHARACTERS:
#         temp.append("Beat Lunarcy Smack Arena With " + x)
#     tempLocations = get_location_names_with_ids(
#         temp
#     )
#     sp2smack.add_locations(tempLocations)

#     temp = ["Beat Lunarcy Race Arena"]
#     for x in CHARACTERS:
#         temp.append("Beat Lunarcy Race Arena With " + x)
#     tempLocations = get_location_names_with_ids(
#         temp
#     )
#     sp2race.add_locations(tempLocations)

#     temp = ["Beat Lunarcy Flag Arena"]
#     for x in CHARACTERS:
#         temp.append("Beat Lunarcy Flag Arena With " + x)
#     tempLocations = get_location_names_with_ids(
#         temp
#     )
#     sp2flag.add_locations(tempLocations)
    
#     temp = ["Beat Shooting Stars Smack Arena"]
#     for x in CHARACTERS:
#         temp.append("Beat Shooting Stars Smack Arena With " + x)
#     tempLocations = get_location_names_with_ids(
#         temp
#     )
#     sp3smack.add_locations(tempLocations)
    
#     temp = ["Beat Shooting Stars Race Arena"]
#     for x in CHARACTERS:
#         temp.append("Beat Shooting Stars Race Arena With " + x)
#     tempLocations = get_location_names_with_ids(
#         temp
#     )
#     sp3race.add_locations(tempLocations)

#     temp = ["Beat Shooting Stars Flag Arena"]
#     for x in CHARACTERS:
#         temp.append("Beat Shooting Stars Flag Arena With " + x)
#     tempLocations = get_location_names_with_ids(
#         temp
#     )
#     sp3flag.add_locations(tempLocations)

#     #CHARACTER REGIONS
#     temp = ["Beat All Arenas with Violet"]
#     for x in MAPS:
#         temp.append("Beat " +  x  + " With Violet")
#     tempLocations = get_location_names_with_ids(
#         temp
#     )
#     violet.add_locations(tempLocations)

#     temp = ["Beat All Arenas with B.T. Bruno"]
#     for x in MAPS:
#         temp.append("Beat " +  x  + " With B.T. Bruno")
#     tempLocations = get_location_names_with_ids(
#         temp
#     )
#     bruno.add_locations(tempLocations)
#     temp = ["Beat All Arenas with Sinder"]
#     for x in MAPS:
#         temp.append("Beat " +  x  + " With Sinder")
#     tempLocations = get_location_names_with_ids(
#         temp
#     )
#     sinder.add_locations(tempLocations)
#     temp = ["Beat All Arenas with Dominique"]
#     for x in MAPS:
#         temp.append("Beat " +  x  + " With Dominique")
#     tempLocations = get_location_names_with_ids(
#         temp
#     )
#     dominique.add_locations(tempLocations)
#     temp = ["Beat All Arenas with Fowl Mouth"]
#     for x in MAPS:
#         temp.append("Beat " +  x  + " With Fowl Mouth")
#     tempLocations = get_location_names_with_ids(
#         temp
#     )
#     fowlMouth.add_locations(tempLocations)
#     temp = ["Beat All Arenas with Flemming"]
#     for x in MAPS:
#         temp.append("Beat " +  x  + " With Flemming")
#     tempLocations = get_location_names_with_ids(
#         temp
#     )
#     flemming.add_locations(tempLocations)
#     temp = ["Beat All Arenas with Whack Angus"]
#     for x in MAPS:
#         temp.append("Beat " +  x  + " With Whack Angus")
#     tempLocations = get_location_names_with_ids(
#         temp
#     )
#     whangus.add_locations(tempLocations)
#     temp = ["Beat All Arenas with T. Wrecks"]
#     for x in MAPS:
#         temp.append("Beat " +  x  + " With T. Wrecks")
#     tempLocations = get_location_names_with_ids(
#         temp
#     )
#     twrecks.add_locations(tempLocations)
#     temp = ["Beat All Arenas with Count Earl"]
#     for x in MAPS:
#         temp.append("Beat " +  x  + " With Count Earl")
#     tempLocations = get_location_names_with_ids(
#         temp
#     )
#     earl.add_locations(tempLocations)
#     temp = ["Beat All Arenas with Brian the Brain"]
#     for x in MAPS:
#         temp.append("Beat " +  x  + " With Brian the Brain")
#     tempLocations = get_location_names_with_ids(
#         temp
#     )
#     brain.add_locations(tempLocations)


    


def create_events(world):

    smacks = world.get_region("Smack Attack Arenas")
    race = world.get_region("Race Arenas")
    flag = world.get_region("Flag Race Arenas")
    
    smacks.add_event(
        "All Smack Arenas", "Smack Arenas Complete", location_type=CelDamageLocation, item_type=items.CelDamageItem
    )
    race.add_event(
        "All Race Arenas", "Race Arenas Complete", location_type=CelDamageLocation, item_type=items.CelDamageItem
    )
    flag.add_event(
        "All Flag Arenas", "Flag Arenas Complete", location_type=CelDamageLocation, item_type=items.CelDamageItem
    )
    