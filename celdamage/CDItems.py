
from __future__ import annotations

from typing import TYPE_CHECKING
from CommonClient import logger
from collections import Counter

from .items import item_table, item_id_to_name, item_name_to_id, WEAPONS
from .locations import CHARACTERS, MAPS

if TYPE_CHECKING:
    from .CDClient import CDContext






PROGRESSIVE_ITEMS = {
    "Progressive Lap Reducer",
    "Progressive Smack Reducer",
    "Progressive AI Difficulty Reducer"
}

UNLOCK_MODE_ADDRESS = 0x802E124C
WEAPON_UNLOCK_BASE = 0x802C548C
WEAPON_ENABLE_BASE = 0x802C3F30

RENDER_MODE_ADDRESS = 0x802C55D8
SMACK_CURRENT_ADDRESS = 0x802C5480
SMACK_REFERENCE_ADDRESS = 0x802C3F0C

LAP_CURRENT_ADDRESS = 0x802C547C
LAP_REFERENCE_ADDRESS = 0x802C3F08

WEAPON_ENABLE_ACTIVE_LOW = False

AI_DIFFICULTY_ADDRESS = 0x802BE570
AI_DIFFICULTY_NAMES = {
    0: "Toon Training",
    1: "Toon Pro",
    2: "Insane Toon"
}
CHARACTER_SELECTION_ADDRESS = 0x80036488

CHARACTER_SELECTION_ORIGINAL = bytes.fromhex(
    "5760063F 4182FF54"
)



def apply_item(ctx: CDContext, item_id: int) -> bool:
    """Apply an Archipelago item to Cel Damage memory."""

    item_name = item_id_to_name.get(item_id)

    if item_name is None:
        return False

    item_data = item_table[item_name]

    address = item_data.ram_addr
    bit = item_data.bit_position

    if address is None or bit is None:
        return False

    # Progressive items require separate handling.
    if item_name in PROGRESSIVE_ITEMS:
        return False


    size = 1

    if not 0 <= bit < size * 8:
        raise ValueError(
            f"Invalid bit position for {item_name}: {bit}"
        )

    # Read the current memory value.
    current_value = int.from_bytes(
        ctx.dolphin.read_bytes(address, size),
        byteorder="big"
    )

    mask = 1 << bit

    # The item is already unlocked if its bit is 0.
    if (current_value & mask) == 0:
        return False

    # Clear the item's bit while preserving all other bits.
    new_value = current_value & ~mask

    ctx.dolphin.write_bytes(
        address,
        new_value.to_bytes(size, byteorder="big")
    )

    logger.info(f"Unlocked: {item_name}")

    return True

def get_reducer_requirements(ctx):
    counts = Counter(
        item.item for item in ctx.items_received
    )

    smacks = calculate_requirement(
        ctx.smack_start,
        ctx.smack_minimum,
        counts[item_name_to_id["Progressive Smack Reducer"]],
        ctx.smack_reducer_count
    )

    laps = calculate_requirement(
        ctx.lap_start,
        ctx.lap_minimum,
        counts[item_name_to_id["Progressive Lap Reducer"]],
        ctx.lap_reducer_count
    )

    return smacks, laps


def refresh_all_items(ctx: CDContext) -> None:
    """Synchronize all unlocks with Archipelago inventory."""

    if ctx.slot is None:
        return

    if not ctx.dolphin.is_connected():
        return

    if not ctx.inventory_ready:
        return

    received_ids = {
        item.item for item in ctx.items_received
    }

    # A valid seed must contain a starting character.
    if not any(
        item_table[character].code in received_ids
        for character in CHARACTERS
    ):
        return

    memory_masks = {}

    for item_name, data in item_table.items():

        # Reducers are not ordinary unlock flags.
        if item_name in PROGRESSIVE_ITEMS:
            continue

        # Let the game control arena access in vanilla mode.
        if item_name in MAPS and ctx.level_access != 1:
            continue

        address = data.ram_addr
        bit = data.bit_position

        if address is None or bit is None:
            continue

        if not 0 <= bit < 8:
            raise ValueError(
                f"Invalid bit position for {item_name}"
            )

        mask = 1 << bit

        if address not in memory_masks:
            memory_masks[address] = {
                "lock": 0,
                "unlock": 0
            }

        if data.code in received_ids:

            # Received items must have their bits cleared.
            memory_masks[address]["unlock"] |= mask

        else:

            # Unreceived items must have their bits set.
            memory_masks[address]["lock"] |= mask

        # # Synchronize weapon enable flags.
        if item_name in WEAPONS:

            enabled_address = (
                WEAPON_ENABLE_BASE
                + (address - WEAPON_UNLOCK_BASE)
            )

            if enabled_address not in memory_masks:
                memory_masks[enabled_address] = {
                    "lock": 0,
                    "unlock": 0
                }

            received = data.code in received_ids

            if received == WEAPON_ENABLE_ACTIVE_LOW:
                memory_masks[enabled_address]["unlock"] |= mask
            else:
                memory_masks[enabled_address]["lock"] |= mask
    
    if ctx.level_access == 1:

        for address in range(0x802C5494, 0x802C54A0):

            if address not in memory_masks:
                memory_masks[address] = {
                    "lock": 0,
                    "unlock": 0
                }

            # Clear bit 3.
            memory_masks[address]["unlock"] |= (1 << 3)

    for address, masks in memory_masks.items():

        current = ctx.dolphin.read_byte(address)

        updated = current

        # Lock unreceived items.
        updated |= masks["lock"]

        # Unlock received items.
        updated &= ~masks["unlock"]

        # Only write when memory needs changing.
        if updated != current:
            ctx.dolphin.write_byte(address, updated)

# def enforce_unlock_mode(ctx: CDContext) -> None:
#     """Keep Cel Damage unlock progression enabled."""

#     if ctx.slot is None:
#         return

#     if not ctx.inventory_ready:
#         return

#     if not ctx.dolphin.is_connected():
#         return

#     if ctx.dolphin.read_byte(UNLOCK_MODE_ADDRESS) != 1:
#         ctx.dolphin.write_byte(UNLOCK_MODE_ADDRESS, 1)

def sync_unlock_requirements(ctx: CDContext) -> None:
    """Synchronize unlock requirements with current match settings."""

    if ctx.slot is None:
        return

    if not ctx.inventory_ready:
        return

    if not ctx.dolphin.is_connected():
        return

    settings = [
        # Name, current address, reference address, size
        ("Smacks",     0x802C5480, 0x802C3F0C, 4),
        ("Laps",       0x802C547C, 0x802C3F08, 4),
        ("Flag Speed", 0x802C54B4, 0x802C3F38, 4),
    ]

    for name, current_addr, reference_addr, size in settings:

        current = ctx.dolphin.read_bytes(
            current_addr, size
        )

        reference = ctx.dolphin.read_bytes(
            reference_addr, size
        )

        if current != reference:

            ctx.dolphin.write_bytes(
                reference_addr, current
            )

            logger.info(
                f"Synchronized {name} unlock requirement: "
                f"{current.hex().upper()}"
            )

def write_requirement(
    ctx: CDContext,
    address: int,
    value: int
) -> None:

    data = value.to_bytes(4, byteorder="big")

    current = ctx.dolphin.read_bytes(address, 4)

    if current != data:
        ctx.dolphin.write_bytes(address, data)

def calculate_requirement(
    maximum: int,
    minimum: int,
    received: int,
    total_reducers: int
) -> int:

    difference = maximum - minimum

    # Determine how many reducers can actually have an effect.
    effective_reducers = min(total_reducers, difference)

    if effective_reducers <= 0:
        return maximum

    received = max(0, min(received, effective_reducers))

    reduction = (
        difference * received
        // effective_reducers
    )

    return max(minimum, maximum - reduction)

def sync_reducers(ctx):
    if not ctx.inventory_ready:
        return
    
    minimum_smacks, minimum_laps = get_reducer_requirements(ctx)

    smacks = minimum_smacks
    laps = minimum_laps

    # counts = Counter(item.item for item in ctx.items_received)

    # smack_count = counts[
    #     item_name_to_id["Progressive Smack Reducer"]
    # ]

    if ctx.smack_override is not None:
        smacks = max(
            minimum_smacks,
            min(ctx.smack_override, ctx.smack_start)
        )

    if ctx.lap_override is not None:
        laps = max(
            minimum_laps,
            min(ctx.lap_override, ctx.lap_start)
        )


    # lap_count = counts[
    #     item_name_to_id["Progressive Lap Reducer"]
    # ]

    #  smacks = calculate_requirement(
    #     ctx.smack_start,
    #     ctx.smack_minimum,
    #     smack_count,
    #     ctx.smack_reducer_count
    # )

    # laps = calculate_requirement(
    #     ctx.lap_start,
    #     ctx.lap_minimum,
    #     lap_count,
    #     ctx.lap_reducer_count
    # )



    write_requirement(ctx, SMACK_CURRENT_ADDRESS, smacks)
    write_requirement(ctx, SMACK_REFERENCE_ADDRESS, smacks)

    write_requirement(ctx, LAP_CURRENT_ADDRESS, laps)
    write_requirement(ctx, LAP_REFERENCE_ADDRESS, laps)

def sync_render_mode(ctx: CDContext) -> None:
    """Apply the starting render mode and received swaps."""

    if ctx.slot is None:
        return

    if not ctx.inventory_ready:
        return

    if not ctx.dolphin.is_connected():
        return

    if ctx.render_mode not in (0, 1):
        return

    swap_id = item_table["Render Mode Swap"].code

    swap_count = sum(
        1 for item in ctx.items_received
        if item.item == swap_id
    )

    desired_mode = ctx.render_mode ^ (swap_count % 2)

    current_mode = ctx.dolphin.read_byte(
        RENDER_MODE_ADDRESS
    )

    if current_mode != desired_mode:

        ctx.dolphin.write_byte(
            RENDER_MODE_ADDRESS,
            desired_mode
        )

        mode_name = (
            "Cartoon" if desired_mode == 0 else "Plastic"
        )
def get_minimum_difficulty(ctx):

    reducer_id = item_name_to_id[
       "Progressive AI Difficulty Reducer"
    ]

    count = sum(
        item.item == reducer_id
        for item in ctx.items_received
    )

    return max(0, 2 - count)

def sync_ai_difficulty(ctx: CDContext) -> None:
    minimum = get_minimum_difficulty(ctx)

    desired_difficulty = minimum

    if ctx.difficulty_override is not None:

        desired_difficulty = max(
            minimum,
            min(ctx.difficulty_override, 2)
        )

    current_difficulty = ctx.dolphin.read_byte(
        AI_DIFFICULTY_ADDRESS
    )

    if current_difficulty != desired_difficulty:

        ctx.dolphin.write_byte(
            AI_DIFFICULTY_ADDRESS,
            desired_difficulty
        )

