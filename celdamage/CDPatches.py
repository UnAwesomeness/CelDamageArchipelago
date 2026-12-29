from __future__ import annotations

from typing import TYPE_CHECKING
from CommonClient import logger

from .items import item_name_to_id
from .locations import CHARACTERS

if TYPE_CHECKING:
    from .CDClient import CDContext


# Weapon validation
WEAPON_VALIDATION_ADDRESS = 0x801B4184

WEAPON_VALIDATION_ORIGINAL = bytes.fromhex(
    "4182000C"
)

WEAPON_VALIDATION_PATCH = bytes.fromhex(
    "4800000C"
)


# AI difficulty validation
AI_VALIDATION_ADDRESS = 0x801B41B4

AI_VALIDATION_ORIGINAL = bytes.fromhex(
    "4082000C"
)

AI_VALIDATION_PATCH = bytes.fromhex(
    "4800000C"
)


# Character selection
CHARACTER_SELECTION_ADDRESS = 0x80036488

CHARACTER_SELECTION_ORIGINAL = bytes.fromhex(
    "5760063F 4182FF54"
)


def write_patch(
    ctx: CDContext,
    name: str,
    address: int,
    desired: bytes,
    valid_instructions: set[bytes]
) -> None:

    current = ctx.dolphin.read_bytes(
        address,
        len(desired)
    )

    if current == desired:
        return

    if current not in valid_instructions:
        raise RuntimeError(
            f"Cannot apply {name} at 0x{address:08X}. "
            f"Unexpected instructions: {current.hex().upper()}"
        )

    ctx.dolphin.write_bytes(address, desired)

    updated = ctx.dolphin.read_bytes(
        address,
        len(desired)
    )

    if updated != desired:
        raise RuntimeError(
            f"Failed to write {name}."
        )

    # logger.info(f"{name}: instructions updated.")

def apply_weapon_validation_patch(ctx: CDContext) -> None:

    write_patch(
        ctx,
        "Weapon validation patch",
        WEAPON_VALIDATION_ADDRESS,
        WEAPON_VALIDATION_PATCH,
        {
            WEAPON_VALIDATION_ORIGINAL,
            WEAPON_VALIDATION_PATCH
        }
    )

def build_character_selection_patch(character_index: int) -> bytes:

    if not 0 <= character_index <= 9:
        raise ValueError("Invalid character index.")

    comparison = 0x2C1A0000 | character_index
    branch = 0x4082FF54

    return (
        comparison.to_bytes(4, "big")
        + branch.to_bytes(4, "big")
    )


def apply_ai_validation_patch(ctx: CDContext) -> None:

    write_patch(
        ctx,
        "AI difficulty validation patch",
        AI_VALIDATION_ADDRESS,
        AI_VALIDATION_PATCH,
        {
            AI_VALIDATION_ORIGINAL,
            AI_VALIDATION_PATCH
        }
    )

def sync_character_selection_patch(ctx: CDContext) -> None:

    if ctx.slot is None:
        return

    if not ctx.inventory_ready:
        return

    if not ctx.dolphin.is_connected():
        return

    received_ids = {
        item.item for item in ctx.items_received
    }

    unlocked_characters = [
        index
        for index, character in enumerate(CHARACTERS)
        if item_name_to_id[character] in received_ids
    ]

    if not unlocked_characters:
        return

    if len(unlocked_characters) == 1:

        desired = build_character_selection_patch(
            unlocked_characters[0]
        )

    else:
        desired = CHARACTER_SELECTION_ORIGINAL

    current = ctx.dolphin.read_bytes(
        CHARACTER_SELECTION_ADDRESS,
        8
    )

    valid_instructions = {
        CHARACTER_SELECTION_ORIGINAL
    }

    valid_instructions.update(
        build_character_selection_patch(index)
        for index in range(len(CHARACTERS))
    )

    if current not in valid_instructions:
        raise RuntimeError(
            "Unexpected character selection instructions."
        )

    if current != desired:

        ctx.dolphin.write_bytes(
            CHARACTER_SELECTION_ADDRESS,
            desired
        )




def sync_all_patches(ctx: CDContext) -> None:

    if ctx.slot is None:
        return

    if not ctx.inventory_ready:
        return

    if not ctx.dolphin.is_connected():
        return

    apply_weapon_validation_patch(ctx)
    apply_ai_validation_patch(ctx)
    sync_character_selection_patch(ctx)