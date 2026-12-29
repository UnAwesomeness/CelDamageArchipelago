from __future__ import annotations
from typing import TYPE_CHECKING
from BaseClasses import Entrance, Region

from .locations import MAPS, CHARACTERS, ENVIRONMENT_ARENAS, CelDamageLocation
from .items import CelDamageItem

if TYPE_CHECKING:
    from . import CelDamageWorld

def create_and_connect_regions(world: CelDamageWorld) -> None:
    create_all_regions(world)
    #connect_regions(world)

def create_all_regions(world: CelDamageWorld) -> None:
    region_names = [
        "Menu",
        "Smack Attack Arenas",
        "Race Arenas",
        "Flag Race Arenas"
    ] + MAPS + CHARACTERS

    world.multiworld.regions.extend(
        Region(name, world.player, world.multiworld)
        for name in region_names
    )

    connect_regions(world)
        

    # menu = Region("Menu", world.player, world.multiworld)
    # ds1smack = Region("Wild Wooly West Smack Arena", world.player, world.multiworld)
    # ds1race = Region("Wild Wooly West Race Arena", world.player, world.multiworld)
    # ds1flag = Region("Wild Wooly West Flag Arena", world.player, world.multiworld)
    # ds2smack = Region("Death Valley Smack Arena", world.player, world.multiworld)
    # ds2race = Region("Death Valley Race Arena", world.player, world.multiworld)
    # ds2flag = Region("Death Valley Flag Arena", world.player, world.multiworld)
    # ds3smack = Region("Mesa Madness Smack Arena", world.player, world.multiworld)
    # ds3race = Region("Mesa Madness Race Arena", world.player, world.multiworld)
    # ds3flag = Region("Mesa Madness Flag Arena", world.player, world.multiworld)
    # jg1smack = Region("Swamp Stomp Smack Arena", world.player, world.multiworld)
    # jg1race = Region("Swamp Stomp Race Arena", world.player, world.multiworld)
    # jg1flag = Region("Swamp Stomp Flag Arena", world.player, world.multiworld)
    # jg2smack = Region("Temple of Boom Smack Arena", world.player, world.multiworld)
    # jg2race = Region("Temple of Boom Race Arena", world.player, world.multiworld)
    # jg2flag = Region("Temple of Boom Flag Arena", world.player, world.multiworld)
    # jg3smack = Region("Shmoe vs. the Volcano Smack Arena", world.player, world.multiworld)
    # jg3race = Region("Shmoe vs. the Volcano Race Arena", world.player, world.multiworld)
    # jg3flag = Region("Shmoe vs. the Volcano Flag Arena", world.player, world.multiworld)
    # cc1smack = Region("Monster Mosh Smack Arena", world.player, world.multiworld)
    # cc1race = Region("Monster Mosh Race Arena", world.player, world.multiworld)
    # cc1flag = Region("Monster Mosh Flag Arena", world.player, world.multiworld)
    # cc2smack = Region("Count's Castle Smack Arena", world.player, world.multiworld)
    # cc2race = Region("Count's Castle Race Arena", world.player, world.multiworld)
    # cc2flag = Region("Count's Castle Flag Arena", world.player, world.multiworld)
    # cc3smack = Region("Bohemian Rhapsody Smack Arena", world.player, world.multiworld)
    # cc3race = Region("Bohemian Rhapsody Race Arena", world.player, world.multiworld)
    # cc3flag = Region("Bohemian Rhapsody Flag Arena", world.player, world.multiworld)
    # sp1smack = Region("Babbling 5 Smack Arena", world.player, world.multiworld)
    # sp1race = Region("Babbling 5 Race Arena", world.player, world.multiworld)
    # sp1flag = Region("Babbling 5 Flag Arena", world.player, world.multiworld)
    # sp2smack = Region("Lunarcy Smack Arena", world.player, world.multiworld)
    # sp2race = Region("Lunarcy Race Arena", world.player, world.multiworld)
    # sp2flag = Region("Lunarcy Flag Arena", world.player, world.multiworld)
    # sp3smack = Region("Shooting Stars Smack Arena", world.player, world.multiworld)
    # sp3race = Region("Shooting Stars Race Arena", world.player, world.multiworld)
    # sp3flag = Region("Shooting Stars Flag Arena", world.player, world.multiworld)
    # violet = Region("Violet", world.player, world.multiworld)
    # bruno = Region("B.T. Bruno", world.player, world.multiworld)
    # sinder = Region("Sinder", world.player, world.multiworld)
    # dominique = Region("Dominique", world.player, world.multiworld)
    # flemming = Region("Flemming", world.player, world.multiworld)
    # fowlMouth = Region("Fowl Mouth", world.player, world.multiworld)
    # whangus = Region("Whack Angus", world.player, world.multiworld)
    # twrecks = Region("T. Wrecks", world.player, world.multiworld)
    # earl = Region("Count Earl", world.player, world.multiworld)
    # brain = Region("Brian the Brain", world.player, world.multiworld)

    # smack = Region("Smack Attack Arenas", world.player, world.multiworld)
    # race = Region("Race Arenas", world.player, world.multiworld)
    # flag = Region("Flag Race Arenas", world.player, world.multiworld)

    # regions = [menu, smack, race, flag, ds1smack,ds1flag,ds1race,ds2smack,ds2flag,ds2race,ds3smack,ds3flag,ds3race,jg1smack,jg1flag,jg1race,jg2smack,jg2flag,jg2race,jg3smack,jg3flag,jg3race,cc1smack,cc1flag,cc1race,cc2smack,cc2flag,cc2race,cc3smack,cc3flag,cc3race,sp1smack,sp1flag,sp1race,sp2smack,sp2flag,sp2race,sp3smack,sp3flag,sp3race, violet, bruno, sinder, dominique, fowlMouth, flemming, whangus, twrecks, earl, brain]
    # world.multiworld.regions += regions

    # connect_regions(world)
def connect_ticket_regions(world):

    menu = world.get_region("Menu")

    for arena in MAPS:

        menu.connect(
            world.get_region(arena),
            f"Menu to {arena}",
            lambda state, arena=arena:
                state.has(arena, world.player)
        )
def create_vanilla_events(world):

    for arena in MAPS:

        region = world.get_region(arena)

        region.add_event(
            f"Vanilla Event: Beat {arena}",
            f"Victory: {arena}",
            location_type=CelDamageLocation,
            item_type=CelDamageItem
        )
def connect_vanilla_regions(world):

    menu = world.get_region("Menu")
    player = world.player

    create_vanilla_events(world)

    smack_events = [
        f"Victory: {arena}"
        for arena in MAPS
        if arena.endswith("Smack Arena")
    ]

    smack_race_events = [
        f"Victory: {arena}"
        for arena in MAPS
        if (
            arena.endswith("Smack Arena")
            or arena.endswith("Race Arena")
        )
    ]

    for environment, arenas in ENVIRONMENT_ARENAS.items():

        for mode in ["Smack", "Race", "Flag"]:

            for index, arena in enumerate(arenas):

                arena_name = f"{arena} {mode} Arena"

                if index == 0:

                    if mode == "Smack":

                        # Initial Smack Attack arenas.
                        rule = lambda state: True

                    elif mode == "Race":

                        # Win any Smack Attack arena.
                        rule = lambda state: any(
                            state.has(event, player)
                            for event in smack_events
                        )

                    else:

                        # Win four distinct Smack or Race arenas.
                        rule = lambda state: sum(
                            state.has(event, player)
                            for event in smack_race_events
                        ) >= 4

                else:

                    # Win the previous arena in this environment
                    # and game mode.
                    previous_arena = (
                        f"{arenas[index - 1]} {mode} Arena"
                    )

                    rule = (
                        lambda state, previous=previous_arena:
                            state.has(
                                f"Victory: {previous}",
                                player
                            )
                    )

                menu.connect(
                    world.get_region(arena_name),
                    f"Menu to {arena_name}",
                    rule
                )
def connect_regions(world: CelDamageWorld) -> None:
    menu = world.get_region("Menu")

    if world.options.level_access.value == 1:
        connect_ticket_regions(world)
    else:
        connect_vanilla_regions(world)

    # Character access is identical in both modes.
    for character in CHARACTERS:
        menu.connect(
            world.get_region(character),
            f"Menu to {character}",
            lambda state, char=character:
                state.has(char, world.player)
        )

    # Victory condition regions.
    for name in [
        "Smack Attack Arenas",
        "Race Arenas",
        "Flag Race Arenas"
    ]:
        menu.connect(
            world.get_region(name),
            f"Menu to {name}"
        )

    
    
    # menu.connect(world.get_region("Wild Wooly West Smack Arena"), "Menu to ds1Smack", lambda state: state.has("Wild Wooly West Smack Arena", world.player))
    # menu.connect(world.get_region("Wild Wooly West Race Arena"), "Menu to ds1Race", lambda state: state.has("Wild Wooly West Race Arena", world.player))
    # menu.connect(world.get_region("Wild Wooly West Flag Arena"), "Menu to ds1Flag", lambda state: state.has("Wild Wooly West Flag Arena", world.player))
    # menu.connect(world.get_region("Death Valley Smack Arena"), "Menu to ds2Smack", lambda state: state.has("Death Valley Smack Arena", world.player))
    # menu.connect(world.get_region("Death Valley Race Arena"), "Menu to ds2Race", lambda state: state.has("Death Valley Race Arena", world.player))
    # menu.connect(world.get_region("Death Valley Flag Arena"), "Menu to ds2Flag", lambda state: state.has("Death Valley Flag Arena", world.player))
    # menu.connect(world.get_region("Mesa Madness Smack Arena"), "Menu to ds3Smack", lambda state: state.has("Mesa Madness Smack Arena", world.player))
    # menu.connect(world.get_region("Mesa Madness Race Arena"), "Menu to ds3Race", lambda state: state.has("Mesa Madness Race Arena", world.player))
    # menu.connect(world.get_region("Mesa Madness Flag Arena"), "Menu to ds3Flag", lambda state: state.has("Mesa Madness Flag Arena", world.player))
    
    # menu.connect(world.get_region("Swamp Stomp Smack Arena"), "Menu to jg1Smack", lambda state: state.has("Swamp Stomp Smack Arena", world.player))
    # menu.connect(world.get_region("Swamp Stomp Race Arena"), "Menu to jg1Race", lambda state: state.has("Swamp Stomp Race Arena", world.player))
    # menu.connect(world.get_region("Swamp Stomp Flag Arena"), "Menu to jg1Flag", lambda state: state.has("Swamp Stomp Flag Arena", world.player))
    # menu.connect(world.get_region("Temple of Boom Smack Arena"), "Menu to jg2Smack", lambda state: state.has("Temple of Boom Smack Arena", world.player))
    # menu.connect(world.get_region("Temple of Boom Race Arena"), "Menu to jg2Race", lambda state: state.has("Temple of Boom Race Arena", world.player))
    # menu.connect(world.get_region("Temple of Boom Flag Arena"), "Menu to jg2Flag", lambda state: state.has("Temple of Boom Flag Arena", world.player))
    # menu.connect(world.get_region("Shmoe vs. the Volcano Smack Arena"), "Menu to jg3Smack", lambda state: state.has("Shmoe vs. the Volcano Smack Arena", world.player))
    # menu.connect(world.get_region("Shmoe vs. the Volcano Race Arena"), "Menu to jg3Race", lambda state: state.has("Shmoe vs. the Volcano Race Arena", world.player))
    # menu.connect(world.get_region("Shmoe vs. the Volcano Flag Arena"), "Menu to jg3Flag", lambda state: state.has("Shmoe vs. the Volcano Flag Arena", world.player))
    
    # menu.connect(world.get_region("Monster Mosh Smack Arena"), "Menu to cc1Smack", lambda state: state.has("Monster Mosh Smack Arena", world.player))
    # menu.connect(world.get_region("Monster Mosh Race Arena"), "Menu to cc1Race", lambda state: state.has("Monster Mosh Race Arena", world.player))
    # menu.connect(world.get_region("Monster Mosh Flag Arena"), "Menu to cc1Flag", lambda state: state.has("Monster Mosh Flag Arena", world.player))
    # menu.connect(world.get_region("Count's Castle Smack Arena"), "Menu to cc2Smack", lambda state: state.has("Count's Castle Smack Arena", world.player))
    # menu.connect(world.get_region("Count's Castle Race Arena"), "Menu to cc2Race", lambda state: state.has("Count's Castle Race Arena", world.player))
    # menu.connect(world.get_region("Count's Castle Flag Arena"), "Menu to cc2Flag", lambda state: state.has("Count's Castle Flag Arena", world.player))
    # menu.connect(world.get_region("Bohemian Rhapsody Smack Arena"), "Menu to cc3Smack", lambda state: state.has("Bohemian Rhapsody Smack Arena", world.player))
    # menu.connect(world.get_region("Bohemian Rhapsody Race Arena"), "Menu to cc3Race", lambda state: state.has("Bohemian Rhapsody Race Arena", world.player))
    # menu.connect(world.get_region("Bohemian Rhapsody Flag Arena"), "Menu to cc3Flag", lambda state: state.has("Bohemian Rhapsody Flag Arena", world.player))
    
    # menu.connect(world.get_region("Babbling 5 Smack Arena"), "Menu to sp1Smack", lambda state: state.has("Babbling 5 Smack Arena", world.player))
    # menu.connect(world.get_region("Babbling 5 Race Arena"), "Menu to sp1Race", lambda state: state.has("Babbling 5 Race Arena", world.player))
    # menu.connect(world.get_region("Babbling 5 Flag Arena"), "Menu to sp1Flag", lambda state: state.has("Babbling 5 Flag Arena", world.player))
    # menu.connect(world.get_region("Lunarcy Smack Arena"), "Menu to sp2Smack", lambda state: state.has("Lunarcy Smack Arena", world.player))
    # menu.connect(world.get_region("Lunarcy Race Arena"), "Menu to sp2Race", lambda state: state.has("Lunarcy Race Arena", world.player))
    # menu.connect(world.get_region("Lunarcy Flag Arena"), "Menu to sp2Flag", lambda state: state.has("Lunarcy Flag Arena", world.player))
    # menu.connect(world.get_region("Shooting Stars Smack Arena"), "Menu to sp3Smack", lambda state: state.has("Shooting Stars Smack Arena", world.player))
    # menu.connect(world.get_region("Shooting Stars Race Arena"), "Menu to sp3Race", lambda state: state.has("Shooting Stars Race Arena", world.player))
    # menu.connect(world.get_region("Shooting Stars Flag Arena"), "Menu to sp3Flag", lambda state: state.has("Shooting Stars Flag Arena", world.player))
    
    # menu.connect(world.get_region("Violet"), "Menu to Violet", lambda state: state.has("Violet", world.player))
    # menu.connect(world.get_region("B.T. Bruno"), "Menu to B.T. Bruno", lambda state: state.has("B.T. Bruno", world.player))
    # menu.connect(world.get_region("Sinder"), "Menu to Sinder", lambda state: state.has("Sinder", world.player))
    # menu.connect(world.get_region("Dominique"), "Menu to Dominique", lambda state: state.has("Dominique", world.player))
    # menu.connect(world.get_region("Fowl Mouth"), "Menu to Fowl Mouth", lambda state: state.has("Fowl Mouth", world.player))
    # menu.connect(world.get_region("Flemming"), "Menu to Flemming", lambda state: state.has("Flemming", world.player))
    # menu.connect(world.get_region("Whack Angus"), "Menu to Whack Angus", lambda state: state.has("Whack Angus", world.player))
    # menu.connect(world.get_region("T. Wrecks"), "Menu to T. Wrecks", lambda state: state.has("T. Wrecks", world.player))
    # menu.connect(world.get_region("Count Earl"), "Menu to Count Earl", lambda state: state.has("Count Earl", world.player))
    # menu.connect(world.get_region("Brian the Brain"), "Menu to Brian the Brain", lambda state: state.has("Brian the Brain", world.player))
    
    # menu.connect(world.get_region("Flag Race Arenas"), "Menu to Flag Race Arenas")
    # menu.connect(world.get_region("Race Arenas"), "Menu to All Race Arenas")
    # menu.connect(world.get_region("Smack Attack Arenas"), "Menu to Smack Attack Arenas")
