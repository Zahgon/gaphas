from __future__ import annotations

from functools import singledispatch
from typing import TYPE_CHECKING, Protocol

from gaphas.item import Item
from gaphas.types import Pos

if TYPE_CHECKING:
    from gaphas.view import GtkView


class MoveType(Protocol):
    item: Item

    def __init__(self, item: Item, view: GtkView): ...

    def start_move(self, pos: Pos) -> None: ...

    def move(self, pos: Pos) -> None: ...

    def stop_move(self, pos: Pos) -> None: ...


class ItemMove:
    """Aspect for dealing with motion on an item.

    In this case the item is moved.
    """

    last_x: float
    last_y: float

    def __init__(self, item: Item, view: GtkView):
        self.item = item
        self.view = view

    def start_move(self, pos: Pos) -> None:
        self.last_x, self.last_y = pos

    def move(self, pos: Pos) -> None:
        """Move the item.

        x and y are in view coordinates.
        """
        pass

    def stop_move(self, pos: Pos) -> None:
        pass


Move = singledispatch(ItemMove)
