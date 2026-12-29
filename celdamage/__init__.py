from BaseClasses import Tutorial
from worlds.AutoWorld import WebWorld, World
from worlds.LauncherComponents import Component, Type, components, launch_subprocess


from dataclasses import fields
from typing import List

from . import regions, locations, rules, items
from .options import celDamOptions

from worlds.generic.Rules import add_rule

def run_client(*args):
    from .CDClient import main  # lazy import
    launch_subprocess(main, name="Cel Damage Client", args=args)



class CelDamageWeb(WebWorld):
    theme = "stone"
    setup_en = Tutorial(
        "Multiworld Setup Guide",
        "A guide to setting up the Cel Damage Randomizer connected to an Archipelago Multiworld",
        "English",
        "setup_en.md",
        "setup/en",
        ["UnAwesomeness"]
    )
    tutorials = [setup_en]

components.append(
    Component(
        "Cel Damage Client",
        func=run_client,
        game_name="Cel Damage",
        component_type=Type.CLIENT,
        supports_uri=True,
    )
)


class CelDamageWorld(World):
    game = "Cel Damage"
    options = celDamOptions
    options_dataclass = celDamOptions
    web = CelDamageWeb
    topology_present: bool = False

    item_name_to_id = items.item_name_to_id
    item_id_to_name = items.item_id_to_name

    location_name_to_id = locations.location_name_to_id
    location_id_to_name = locations.location_id_to_name

    options: celDamOptions
    options_dataclass = celDamOptions
    itempool: List[items.CelDamageItem]

    def create_regions(self) -> None:
        regions.create_all_regions(self)
        locations.create_all_locations(self)

    def set_rules(self) -> None:
         rules.set_all_rules(self)

    def create_item(self, name: str) -> items.CelDamageItem:
        item_data = items.item_table[name]

        return items.CelDamageItem(
            name,
            item_data.classification,
            item_data.code,
            self.player
        )

    def get_filler_item_name(self) -> str:
        return self.random.choice(
            ["BOOM!", "Render Mode Swap"]
        )
    
    def create_items(self) -> None:
        items.create_all_items(self)

    def fill_slot_data(self) -> dict:
        return {
            "victory_condition":
                self.options.victory_condition.value,

            "charactersanity":
                self.options.charactersanity.value,

            "level_access":
                self.options.level_access.value,

            "movie_select": self.options.movie_select.value,
            "starting_character": self.starting_character,
            "starting_arena": self.starting_arena,
            "starting_weapon": self.starting_weapon,
            "render_mode": self.options.render_mode.value,
            "smack_start": self.options.smack_start.value,
            "smack_minimum": self.options.smack_minimum.value,
            "smack_reducer_count": self.options.smack_reducer_count.value,

            "lap_start": self.options.lap_start.value,
            "lap_minimum": self.options.lap_minimum.value,
            "lap_reducer_count": self.options.lap_reducer_count.value
        }
    def generate_early(self) -> None:

        options = self.options

        if options.smack_minimum.value > options.smack_start.value:
            temp = options.smack_minimum.value
            options.smack_minimum.value = options.smack_start.value
            options.smack_start.value = temp

        if options.lap_minimum.value > options.lap_start.value:
            temp = options.lap_minimum.value
            options.lap_minimum.value = options.lap_start.value
            options.lap_start.value = temp

        # if options.smack_reducer_count.value > (
        #     options.smack_start.value
        #     - options.smack_minimum.value
        # ):
        #     raise ValueError(
        #         "Too many Smack Reducers for the configured "
        #         "smack requirement range."
        #     )

        # if options.lap_reducer_count.value > (
        #     options.lap_start.value
        #     - options.lap_minimum.value
        # ):
        #     raise ValueError(
        #         "Too many Lap Reducers for the configured "
        #         "lap requirement range."
        #     )