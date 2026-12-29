from dataclasses import dataclass

from Options import Choice, PerGameCommonOptions, Toggle, NamedRange


class LevelAccess(Choice):
    """If on "vanilla", the arenas are accessed in the way they are in the base game (e.g. beating Wild Wooly World unlocks Death Valley, beating 4 smack attacks unlocks Gate Relay, etc.).
    If on "tickets", each arena has a ticket item that must be acquired to access the arena.
    To reduce generation failures in testing, you'll automatically receive one free ticket at the start."""
    display_name = "Level Access"
    option_vanilla = 0
    option_tickets = 1
    default = 1


class VictoryCondition(Choice):
    """Determines how to complete the game."""
    display_name = "Victory Condition"
    option_all_smacks = 0
    option_all_flags = 2
    option_all_races = 1
    option_all_arenas = 3
    option_movie = 4

class MovieSelect(Choice):
    """Determines which finale movie is the victory condition IF movie victory condition is selected."""
    display_name = "MovieSelect"
    option_violet = 0
    option_btbruno = 1
    option_sinder = 2
    option_dominique = 3
    option_fowl_mouth = 4
    option_flemming = 5
    option_whack_angus = 6
    option_t_wrecks = 7
    option_count_earl = 8
    option_brian = 9

    default = option_violet

class CharacterSanity(Toggle):
    """Determines whether completing each level with each character is a check. This adds 360 locations to the game."""
    display_name = "Character Insanity"
    default = 1


class StartingCharacter(Choice):
    """Determines which character you start with."""
    display_name = "Starting Character"
    option_violet = 0
    option_btbruno = 1
    option_sinder = 2
    option_dominique = 3
    option_fowl_mouth = 4
    option_flemming = 5
    option_whack_angus = 6
    option_t_wrecks = 7
    option_count_earl = 8
    option_brian = 9
 

    default = 0


class RenderMode(Choice):
    option_cartoon = 0
    option_plastic = 1

    default = 0

class StartingSmacks(NamedRange):
    """The Number of Smacks Required to win a Smack Attack Arena before receiving reducers."""
    display_name = "Starting Smacks Required"

    range_start = 50
    range_end = 5000
    default = 1000
    
    special_range_names = {
        "hard" : 1500,
        "easy" : 250,
        "vanilla" : 500
    }

class MinimumSmacks(NamedRange):
    """The Minimum Number of Smacks Required to win a Smack Attack Arena, after receiving all reducers."""
    display_name = "Minimum Smacks Required"

    range_start = 50
    range_end = 5000

    default = 100
    special_range_names = {
        "hard" : 750, 
        "easy" : 100,
        "vanilla" : 500
    }

class SmackReducers(NamedRange):
    """Number of Smack Attack Reducer Items"""
    display_name = "Number of Smack Attack Reducers"

    range_start = 0 
    range_end = 300

    default = 6
    special_range_names = {
        "hard" : 0,
        "easy" : 20,
        "vanilla" : 0
    }

class StartingLaps(NamedRange):
    """The Number of Laps Required to win a Gate Relay Arena before receiving reducers."""
    display_name = "Starting Number of Laps"

    range_start = 1
    range_end = 200
    default = 40
    special_range_names = {
        "vanilla" : 20,
        "hard" : 80,
        "easy" : 15
    }

class MinimumLaps(NamedRange):
    """The Minimum Number of Laps Required to win a Gate Relay Arena after receiving all reducers."""
    display_name = "Minimum Number of Laps"

    range_start = 1
    range_end = 200
    default = 5
    special_range_names = {
        "vanilla" : 20,
        "hard" : 30,
        "easy" : 5
    }

class LapReducers(NamedRange):
    """Number of Lap Reducer Items"""
    display_name = "Number of Lap Reducers"

    range_start = 0
    range_end = 300
    default = 6
    special_range_names = {
        "hard" : 0,
        "easy" : 20,
        "vanilla" : 0
    }


@dataclass
class celDamOptions(PerGameCommonOptions):
    level_access: LevelAccess
    starting_char: StartingCharacter
    victory_condition: VictoryCondition
    charactersanity: CharacterSanity
    movie_select: MovieSelect
    render_mode: RenderMode
    smack_start: StartingSmacks
    smack_minimum: MinimumSmacks
    smack_reducer_count: SmackReducers

    lap_start: StartingLaps
    lap_minimum: MinimumLaps
    lap_reducer_count: LapReducers