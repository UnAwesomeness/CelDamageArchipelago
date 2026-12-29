
from __future__ import annotations

from typing import Optional

try:
    import dolphin_memory_engine as dme
except ImportError:
    dme = None


GAME_ID = b"GCLE69"
GAME_ID_ADDRESS = 0x80000000


class DolphinConnection:
    """Connection to the original Cel Damage GameCube game in Dolphin."""

    def __init__(self):
        self.connected = False

    @staticmethod
    def available() -> bool:
        return dme is not None

    def connect(self) -> bool:
        if dme is None:
            raise RuntimeError(
                "Dolphin Memory Engine is not installed."
            )

        try:
            if not dme.is_hooked():
                dme.hook()

            if not dme.is_hooked():
                return False

            game_id = dme.read_bytes(GAME_ID_ADDRESS, 6)

            if game_id != GAME_ID:
                dme.un_hook()
                self.connected = False
                return False

            self.connected = True
            return True

        except Exception:
            self.disconnect()
            raise

    def disconnect(self) -> None:
        if dme is not None:
            try:
                if dme.is_hooked():
                    dme.un_hook()
            except Exception:
                pass

        self.connected = False

    def is_connected(self) -> bool:
        if dme is None:
            return False

        try:
            return (
                dme.is_hooked()
                and dme.read_bytes(GAME_ID_ADDRESS, 6) == GAME_ID
            )
        except Exception:
            self.connected = False
            return False

    def read_bytes(self, address: int, size: int) -> bytes:
        if not self.is_connected():
            raise RuntimeError("Cel Damage is not connected.")

        return dme.read_bytes(address, size)

    def read_byte(self, address: int) -> int:
        return self.read_bytes(address, 1)[0]

    def write_bytes(self, address: int, data: bytes) -> None:
        if not self.is_connected():
            raise RuntimeError("Cel Damage is not connected.")

        dme.write_bytes(address, data)

    def write_byte(self, address: int, value: int) -> None:
        self.write_bytes(address, bytes([value & 0xFF]))

    def read_bit(self, address: int, bit: int) -> bool:
        value = self.read_byte(address)
        return bool(value & (1 << bit))

    def set_bit(self, address: int, bit: int) -> None:
        value = self.read_byte(address)
        value |= 1 << bit
        self.write_byte(address, value)

    def clear_bit(self, address: int, bit: int) -> None:
        value = self.read_byte(address)
        value &= ~(1 << bit)
        self.write_byte(address, value)

    def unlock_item(self, address: int, bit: int) -> None:
        self.clear_bit(address, bit)

    def lock_item(self, address: int, bit: int) -> None:
        self.set_bit(address, bit)