from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import CollectionState
from worlds.generic.Rules import add_rule, set_rule
from .locations import MAPS, CHARACTERS
import random

if TYPE_CHECKING:
    from . import CelDamageWorld

def set_all_rules(world:CelDamageWorld) -> None:
    # In order for AP to generate an item layout that is actually possible for the player to complete,
    # we need to define rules for our Entrances and Locations.
    # Note: Regions do not have rules, the Entrances connecting them do!
    # We'll do entrances first, then locations, and then finally we set our victory condition.

    #set_all_entrance_rules(world)
    set_all_location_rules(world)
    set_completion_condition(world)

# def set_all_entrance_rules(world: CelDamageWorld) -> None:
#     mam = 2

def set_all_location_rules(world: CelDamageWorld) -> None:

    for mode in ["Smack", "Race", "Flag"]:

        required_locations = [
            world.get_location(f"Beat {arena}")
            for arena in MAPS
            if arena.endswith(f"{mode} Arena")
        ]

        event_location = world.get_location(
            f"All {mode} Arenas"
        )

        set_rule(
            event_location,
            lambda state, locations=required_locations: all(
                location.can_reach(state)
                for location in locations
            )
        )

def set_completion_condition(world: CelDamageWorld) -> None:

    player = world.player
    goal = world.options.victory_condition.value

    all_arena_events = [
        "Smack Arenas Complete",
        "Race Arenas Complete",
        "Flag Arenas Complete"
    ]

    if goal == 0:

        world.multiworld.completion_condition[player] = (
            lambda state: state.has(
                "Smack Arenas Complete", player
            )
        )

    elif goal == 1:

        world.multiworld.completion_condition[player] = (
            lambda state: state.has(
                "Race Arenas Complete", player
            )
        )

    elif goal == 2:

        world.multiworld.completion_condition[player] = (
            lambda state: state.has(
                "Flag Arenas Complete", player
            )
        )

    elif goal == 3:

        world.multiworld.completion_condition[player] = (
            lambda state: state.has_all(
                all_arena_events, player
            )
        )

    elif goal == 4:

        character = CHARACTERS[
            world.options.movie_select.value
        ]

        world.multiworld.completion_condition[player] = (
            lambda state: (
                state.has(character, player)
                and state.has_all(all_arena_events, player)
            )
        )

    else:
        raise ValueError(f"Invalid victory condition: {goal}")
# def set_completion_condition(world: CelDamageWorld) -> None:
#     if world.options.victory_condition == 0:
#         world.multiworld.completion_condition[world.player] = lambda state: state.has("Smack Arenas Complete", world.player)
#     elif world.options.victory_condition == 1: 
#         world.multiworld.completion_condition[world.player] = lambda state: state.has("Race Arenas Complete", world.player)
#     elif world.options.victory_condition == 2:
#         world.multiworld.completion_condition[world.player] = lambda state: state.has("Flag Arenas Complete", world.player)
#     elif world.options.victory_condition == 3:
#         world.multiworld.completion_condition[world.player] = lambda state: state.has_all(
#         [
#             "Smack Arenas Complete",
#             "Race Arenas Complete",
#             "Flag Arenas Complete"
#         ],
#         world.player
#         )
#     elif world.options.victory_condition == 4 :
#         if world.options.movie_select == 10:
#             world.options.movie_select = random.randint(0,9)
#         if world.options.movie_select == 0 :
#             world.multiworld.completion_condition[world.player] = lambda state: state.has("Violet Victory", world.player)
#         elif world.options.movie_select == 1:
#             world.multiworld.completion_condition[world.player] = lambda state: state.has("B. T. Bruno Victory", world.player)
#         elif world.options.movie_select == 2:
#             world.multiworld.completion_condition[world.player] = lambda state: state.has("Sinder Victory", world.player)
#         elif world.options.movie_select == 3:
#             world.multiworld.completion_condition[world.player] = lambda state: state.has("Dominique Victory", world.player)
#         elif world.options.movie_select == 4:
#             world.multiworld.completion_condition[world.player] = lambda state: state.has("Fowl Mouth Victory", world.player)
#         elif world.options.movie_select == 5:
#             world.multiworld.completion_condition[world.player] = lambda state: state.has("Flemming Victory", world.player)
#         elif world.options.movie_select == 6:
#             world.multiworld.completion_condition[world.player] = lambda state: state.has("Whack Angus Victory", world.player)
#         elif world.options.movie_select == 7:
#             world.multiworld.completion_condition[world.player] = lambda state: state.has("T. Wrecks Victory", world.player)
#         elif world.options.movie_select == 8:
#             world.multiworld.completion_condition[world.player] = lambda state: state.has("Count Earl Victory", world.player)
#         elif world.options.movie_select == 9:
#             world.multiworld.completion_condition[world.player] = lambda state: state.has("Brian The Brain Victory", world.player)