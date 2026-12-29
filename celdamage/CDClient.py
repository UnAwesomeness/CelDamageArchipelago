
from __future__ import annotations

import asyncio
import sys
from .CDItems import refresh_all_items, sync_reducers, sync_render_mode, get_reducer_requirements, get_minimum_difficulty,  sync_ai_difficulty, AI_DIFFICULTY_NAMES
from .CDLocations import check_locations, get_completed_locations, has_completed_goal
from .locations import CHARACTERS, location_id_to_name
from .items import item_id_to_name, item_table, item_name_to_id
from .CDPatches import sync_all_patches


import Utils
from NetUtils import ClientStatus
from CommonClient import (
    CommonContext,
    ClientCommandProcessor,
    get_base_parser,
    gui_enabled,
    server_loop,
    logger,
)

from .CDMemory import DolphinConnection


class CDCommandProcessor(ClientCommandProcessor):

    def _cmd_dolphin(self):
        """Display Dolphin connection status."""
        if self.ctx.dolphin.is_connected():
            self.output("Connected to Cel Damage in Dolphin.")
        else:
            self.output("Cel Damage is not connected.")

    def _cmd_resync(self):
        """Request item synchronization from Archipelago."""

        if self.ctx.slot is None:
            self.output("Not connected to Archipelago.")
            return

        Utils.async_start(
            self.ctx.send_msgs([{"cmd": "Sync"}])
        )

        self.output("Synchronization requested.")

    # def _cmd_testitem(self, item_id: str = ""):
    #     """Test an item unlock using its Archipelago ID."""

    #     if not self.ctx.dolphin.is_connected():
    #         self.output("Dolphin is not connected.")
    #         return

    #     if self.ctx.slot is not None:
    #         self.output("Disconnect from the multiworld before testing.")
    #         return

    #     try:
    #         item_id = int(item_id)
    #     except ValueError:
    #         self.output("Usage: /testitem <item_id>")
    #         return

    #     item_name = item_id_to_name.get(item_id)

    #     if item_name is None:
    #         self.output("Unknown item ID.")
    #         return

    #     try:
    #         self.output(f"Testing item: {item_name}")

    #         if apply_item(self.ctx, item_id):
    #             self.output(f"Memory updated: {item_name}")
    #         else:
    #             self.output(
    #                 f"{item_name} is already unlocked "
    #                 "or its implementation is disabled."
    #             )

    #     except Exception as error:
    #         self.output(f"Item test failed: {error}")

    # def _cmd_inspectitem(self, item_id: str = ""):
    #     """Inspect an item's memory without changing it."""

    #     if not self.ctx.dolphin.is_connected():
    #         self.output("Dolphin is not connected.")
    #         return

    #     try:
    #         item_name = item_id_to_name.get(int(item_id))

    #         if item_name is None:
    #             self.output("Unknown item ID.")
    #             return

    #         data = item_table[item_name]

    #         if data.ram_addr is None or data.bit_position is None:
    #             self.output("Item has no memory definition.")
    #             return

    #         address = data.ram_addr
    #         bit = data.bit_position

    #         raw = self.ctx.dolphin.read_byte(address)
    #         mask = 1 << bit

    #         self.output(f"Item: {item_name}")
    #         self.output(f"Address: 0x{address:08X}")
    #         self.output(f"Bit position: {bit}")
    #         self.output(f"Raw memory: 0x{raw:02X}")
    #         self.output(f"Binary: {raw:08b}")
    #         self.output(f"Mask: {mask:08b}")
    #         self.output(f"Bit is set: {bool(raw & mask)}")

    #     except Exception as error:
    #         self.output(f"Inspection failed: {error}")

    
    def can_modify_settings(self) -> bool:

        if not self.ctx.dolphin.is_connected():
            self.output("Dolphin is not connected.")
            return False

        if self.ctx.slot is None:
            self.output("Not connected to Archipelago.")
            return False

        if not self.ctx.inventory_ready:
            self.output("Waiting for inventory synchronization.")
            return False

        return True

    def _cmd_setsmacks(self, value: str = ""):
        """Set smacks within your unlocked range."""

        if not self.can_modify_settings():
            return

        minimum, _ = get_reducer_requirements(self.ctx)
        maximum = self.ctx.smack_start

        if value.lower() == "auto":
            self.ctx.smack_override = None
            sync_reducers(self.ctx)
            self.output("Automatic smack reductions enabled.")
            return

        try:
            smacks = int(value)
        except ValueError:
            self.output(
                f"Usage: /setsmacks <{minimum}-{maximum} or auto>"
            )
            return

        if not minimum <= smacks <= maximum:
            self.output(
                f"Smacks must be between {minimum} and {maximum}."
            )
            return

        self.ctx.smack_override = smacks

        sync_reducers(self.ctx)

        self.output(f"Smack requirement set to {smacks}.")
        
    def _cmd_setlaps(self, value: str = ""):
        """Set laps within your unlocked range."""

        if not self.can_modify_settings():
            return

        _, minimum = get_reducer_requirements(self.ctx)
        maximum = self.ctx.lap_start

        if value.lower() == "auto":
            self.ctx.lap_override = None
            sync_reducers(self.ctx)
            self.output("Automatic lap reductions enabled.")
            return

        try:
            laps = int(value)
        except ValueError:
            self.output(
                f"Usage: /setlaps <{minimum}-{maximum} or auto>"
            )
            return

        if not minimum <= laps <= maximum:
            self.output(
                f"Laps must be between {minimum} and {maximum}."
            )
            return

        self.ctx.lap_override = laps

        sync_reducers(self.ctx)

        self.output(f"Lap requirement set to {laps}.")

        
    def _cmd_checklocations(self):
        """Display detected arena completions."""

        if not self.ctx.dolphin.is_connected():
            self.output("Dolphin is not connected.")
            return

        completed = get_completed_locations(self.ctx)

        for location_id in sorted(completed):
            self.output(location_id_to_name[location_id])

        self.output(f"Total completed checks: {len(completed)}")

    def _cmd_setdifficulty(self, value: str = ""):
        """Select an unlocked AI difficulty."""

        if not self.can_modify_settings():
            return


        minimum = get_minimum_difficulty(self.ctx)

        value = value.strip().lower()

        if value == "auto":

            self.ctx.difficulty_override = None

            sync_ai_difficulty(self.ctx)

            self.output(
                "Automatic AI difficulty reductions enabled."
            )

            return

        difficulties = {
            "0": 0,
            "1": 1,
            "2": 2,
            "training": 0,
            "pro": 1,
            "insane": 2,
            "toon training": 0,
            "toon pro": 1,
            "insane toon": 2
        }

        difficulty = difficulties.get(value)

        if difficulty is None:

            self.output(
                "Usage: /setdifficulty "
                "<training/pro/insane/auto>"
            )

            return

        if not minimum <= difficulty <= 2:

            self.output(
                f"{AI_DIFFICULTY_NAMES[difficulty]} "
                "has not been unlocked."
            )

            self.output(
                "Easiest available difficulty: "
                f"{AI_DIFFICULTY_NAMES[minimum]}"
            )

            return

        self.ctx.difficulty_override = difficulty

        sync_ai_difficulty(self.ctx)

        self.output(
            "Selected AI difficulty: "
            f"{AI_DIFFICULTY_NAMES[difficulty]}"
        )


class CDContext(CommonContext):

    command_processor = CDCommandProcessor

    game = "Cel Damage"
    tags = {"AP"}

    def __init__(self, server_address, password):
        super().__init__(server_address, password)

        self.dolphin = DolphinConnection()

        self.dolphin_status = "Waiting for Dolphin"
        self.last_received_index = 0

        self.locations_checked = set()
        self.finished_game = False
        self.goal = None
        self.inventory_ready = False
        self.level_access = None    
        self.starting_character = None
        self.starting_arena = None
        self.starting_weapon = None
        self.render_mode = None
        self.movie_select = None
        self.smack_start = 1000
        self.smack_minimum = 100
        self.smack_reducer_count = 6
        self.smack_override = None
        self.lap_override = None
        self.difficulty_override = None
        self.lap_start = 40
        self.lap_minimum = 5
        self.lap_reducer_count = 6
        self.difficulty_override = None

    items_handling = 0b111

    async def server_auth(self, password_requested: bool = False):
        if password_requested and not self.password:
            await super().server_auth(password_requested)

        await self.get_username()
        await self.send_connect()

    def on_package(self, cmd: str, args: dict):

        super().on_package(cmd, args)

        if cmd == "Connected":

            self.inventory_ready = False

            slot_data = args.get("slot_data", {})

            self.goal = slot_data.get("victory_condition")
            self.level_access = slot_data.get("level_access")
            self.movie_select = slot_data.get("movie_select")

            self.starting_character = slot_data.get(
                "starting_character", "Unknown"
            )

            self.starting_arena = slot_data.get(
                "starting_arena", "Unknown"
            )

            self.starting_weapon = slot_data.get(
                "starting_weapon", "Unknown"
            )
            self.render_mode = slot_data.get("render_mode")
            self.smack_start = slot_data.get("smack_start", 1000)
            self.smack_minimum = slot_data.get("smack_minimum", 100)
            self.smack_reducer_count = slot_data.get("smack_reducer_count", 6)

            self.lap_start = slot_data.get("lap_start", 40)
            self.lap_minimum = slot_data.get("lap_minimum", 5)
            self.lap_reducer_count = slot_data.get("lap_reducer_count", 6)  
            self.difficulty_override = None

            self.display_starting_items()

            

        elif cmd == "ReceivedItems":

            if args.get("index") == 0:
                self.inventory_ready = True
                  
    def display_starting_items(self) -> None:
        if self.goal == 0:
            logger.info("Goal: Beat All 12 Smack Arenas")
        elif self.goal == 1:
            logger.info("Goal: Beat All 12 Gate Relay Arenas")
        elif self.goal == 2:
            logger.info("Goal: Beat All 12 Flag Rally Arenas")
        elif self.goal == 3:
            logger.info("Goal: Beat All 36 Arenas")
        elif self.goal == 4:
            if self.movie_select in range(len(CHARACTERS)):

                logger.info(
                    "Movie Victory Character: "
                    f"{CHARACTERS[self.movie_select]}"
                )

        logger.info("======= Cel Damage Starting Inventory =======")

        logger.info(
            f"Starting Character: {self.starting_character}"
        )

        logger.info(
            f"Starting Arena: {self.starting_arena}"
        )

        logger.info(
            f"Starting Weapon: {self.starting_weapon}"
        )

        logger.info("=========================================")


async def dolphin_watcher(ctx: CDContext):

    while not ctx.exit_event.is_set():

        try:
            if ctx.dolphin.is_connected():
                if ctx.dolphin_status != "Connected":
                    ctx.dolphin_status = "Connected"
                    logger.info(
                        "Connected to Cel Damage in Dolphin!"
                    )

            else:
                if ctx.dolphin.connect():
                    ctx.dolphin_status = "Connected"
                    logger.info(
                        "Detected original Cel Damage GameCube!"
                    )
                else:
                    ctx.dolphin_status = "Waiting for Cel Damage"

        except Exception as error:
            ctx.dolphin_status = "Connection error"
            logger.error(f"Dolphin connection error: {error}")

        await asyncio.sleep(2)


async def game_watcher(ctx: CDContext):

    while not ctx.exit_event.is_set():

        if ctx.slot is not None and ctx.dolphin.is_connected():

            try:

                sync_all_patches(ctx)
                refresh_all_items(ctx)
                sync_reducers(ctx)
                sync_render_mode(ctx)
                sync_ai_difficulty(ctx)
                # enforce_unlock_mode(ctx)    
                check_locations(ctx)

                new_checks = (
                    ctx.locations_checked
                    & ctx.missing_locations
                )

                if new_checks:
                    await ctx.send_msgs([{
                        "cmd": "LocationChecks",
                        "locations": sorted(new_checks)
                    }])

                if not ctx.finished_game and ctx.goal is not None:

                    if has_completed_goal(ctx, ctx.goal):

                        await ctx.send_msgs([{
                            "cmd": "StatusUpdate",
                            "status": ClientStatus.CLIENT_GOAL
                        }])

                        ctx.finished_game = True

                        logger.info("Congratulations! Cel Damage completed!")

            except Exception:
                logger.exception(
                    "Cel Damage synchronization failed"
                )

        await asyncio.sleep(0.5)


def main(*launch_args: str):

    parser = get_base_parser()
    args = parser.parse_args(launch_args)

    async def run_client():

        ctx = CDContext(args.connect, args.password)

        ctx.server_task = asyncio.create_task(
            server_loop(ctx)
        )

        if gui_enabled:
            ctx.run_gui()

        ctx.run_cli()

        dolphin_task = asyncio.create_task(
            dolphin_watcher(ctx)
        )

        game_task = asyncio.create_task(
            game_watcher(ctx)
        )

        await ctx.exit_event.wait()

        ctx.dolphin.disconnect()

        await ctx.shutdown()

        dolphin_task.cancel()
        game_task.cancel()

    asyncio.run(run_client())


if __name__ == "__main__":
    Utils.init_logging("CelDamageClient")
    main(*sys.argv[1:])
