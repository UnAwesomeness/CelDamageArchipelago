
from __future__ import annotations

from typing import TYPE_CHECKING

from .locations import CHARACTERS, MAPS, location_name_to_id, get_arena_variants, ARENA_WEAPON_UNLOCKS, CHARACTER_UNLOCKS, GATE_RELAY_UNLOCK_LOCATIONS, FLAG_RALLY_UNLOCK_LOCATIONS, ENVIRONMENT_COMPLETIONS

if TYPE_CHECKING:
    from .CDClient import CDContext


COMPLETION_BASE_ADDRESS = 0x802BE594
CHARACTER_STRIDE = 12
MODE_STRIDE = 4

# These match your existing Archipelago location names.
GAME_MODES = [
    "Smack",
    "Race",
    "Flag"
]

ARENA_GROUPS = [
    # Space
    [
        "Babbling 5",
        "Lunarcy",
        "Shooting Stars"
    ],

    # Cave
    [
        "Monster Mosh",
        "Count's Castle",
        "Bohemian Rhapsody"
    ],

    # Jungle
    [
        "Swamp Stomp",
        "Temple of Boom",
        "Shmoe vs. the Volcano"
    ],

    # Desert
    [
        "Wild Wooly West",
        "Death Valley",
        "Mesa Madness"
    ]
]


def get_completion_address(
    character_index: int,
    mode_index: int,
    environment_index: int
) -> int:

    return (
        COMPLETION_BASE_ADDRESS
        + character_index * CHARACTER_STRIDE
        + mode_index * MODE_STRIDE
        + environment_index
    )

def check_character_unlocks(completed: set[int]) -> None:

    for location_name, character in CHARACTER_UNLOCKS.items():

        if any(
            location_name_to_id[
                f"Beat {arena} With {character}"
            ] in completed

            for arena in MAPS
        ):

            completed.add(
                location_name_to_id[location_name]
            )
def check_mode_unlocks(completed: set[int]) -> None:

    smack_wins = sum(
        location_name_to_id[f"Beat {arena}"] in completed

        for arena in MAPS
        if arena.endswith("Smack Arena")
    )

    race_wins = sum(
        location_name_to_id[f"Beat {arena}"] in completed

        for arena in MAPS
        if arena.endswith("Race Arena")
    )

    if smack_wins >= 1:

        for location_name in GATE_RELAY_UNLOCK_LOCATIONS:

            completed.add(
                location_name_to_id[location_name]
            )

    if smack_wins + race_wins >= 4:

        for location_name in FLAG_RALLY_UNLOCK_LOCATIONS:

            completed.add(
                location_name_to_id[location_name]
            )
def check_environment_completions(
    completed: set[int]
) -> None:

    for location_name, arenas in ENVIRONMENT_COMPLETIONS.items():

        if all(
            location_name_to_id[f"Beat {arena}"] in completed

            for arena in arenas
        ):

            completed.add(
                location_name_to_id[location_name]
            )


def get_completed_locations(ctx: CDContext) -> set[int]:
    """Read completed arenas from Cel Damage memory."""

    completed = set()

    if not ctx.dolphin.is_connected():
        return completed

    # Read all 120 bytes in one operation.
    size = len(CHARACTERS) * CHARACTER_STRIDE

    memory = ctx.dolphin.read_bytes(
        COMPLETION_BASE_ADDRESS,
        size
    )

    if len(memory) != size:
        raise RuntimeError("Incomplete completion memory read.")

    for char_index, character in enumerate(CHARACTERS):

        for mode_index, mode in enumerate(GAME_MODES):

            for group_index, arenas in enumerate(ARENA_GROUPS):

                offset = (
                    char_index * CHARACTER_STRIDE
                    + mode_index * MODE_STRIDE
                    + group_index
                )

                flags = memory[offset]

                for bit, arena in enumerate(arenas):

                    # Completion flags are active-high.
                    if not (flags & (1 << bit)):
                        continue

                    arena_name = f"{arena} {mode} Arena"

                    general_name = f"Beat {arena_name}"

                    character_name = (
                        f"Beat {arena_name} With {character}"
                    )

                    if general_name in location_name_to_id:
                        completed.add(
                            location_name_to_id[general_name]
                        )

                    if character_name in location_name_to_id:
                        completed.add(
                            location_name_to_id[character_name]
                        )
    for location_name, arena_name in ARENA_WEAPON_UNLOCKS.items():

        if any(
            location_name_to_id[f"Beat {arena}"] in completed
            for arena in get_arena_variants(arena_name)
        ):

            completed.add(
                location_name_to_id[location_name]
            )

    check_character_unlocks(completed)
    check_mode_unlocks(completed)
    check_environment_completions(completed)

    return completed


def check_locations(ctx: CDContext) -> None:
    """Queue completed locations that exist in this seed."""

    if ctx.slot is None:
        return

    completed = get_completed_locations(ctx)

    # Excludes locations disabled by generation options.
    ctx.locations_checked.update(
        completed & ctx.missing_locations
    )

def has_completed_goal(ctx: CDContext, goal: int) -> bool:

    completed = get_completed_locations(ctx)

    # All Smack Attack arenas.
    if goal == 0:

        required_locations = [
            f"Beat {arena}"
            for arena in MAPS
            if arena.endswith("Smack Arena")
        ]

    # All Gate Relay arenas.
    elif goal == 1:

        required_locations = [
            f"Beat {arena}"
            for arena in MAPS
            if arena.endswith("Race Arena")
        ]

    # All Flag Rally arenas.
    elif goal == 2:

        required_locations = [
            f"Beat {arena}"
            for arena in MAPS
            if arena.endswith("Flag Arena")
        ]

    # All arenas with any character.
    elif goal == 3:

        required_locations = [
            f"Beat {arena}"
            for arena in MAPS
        ]

    # All arenas with the selected movie character.
    elif goal == 4:

        if ctx.movie_select not in range(len(CHARACTERS)):
            return False

        character = CHARACTERS[ctx.movie_select]

        required_locations = [
            f"Beat {arena} With {character}"
            for arena in MAPS
        ]

    else:
        return False

    return all(
        location_name_to_id[name] in completed
        for name in required_locations
    )