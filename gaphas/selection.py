from __future__ import annotations

from collections.abc import Callable, Collection

from gaphas.item import Item


class Selection:
    def __init__(self):
        super().__init__()
        self._selected_items: set[Item] = set()
        self._focused_item: Item | None = None
        self._hovered_item: Item | None = None
        self._handlers: set[Callable[[Item | None], None]] = set()

    def add_handler(self, handler: Callable[[Item | None], None]) -> None:
        """Add a callback handler, triggered when a constraint is resolved."""
        self._handlers.add(handler)

    def remove_handler(self, handler: Callable[[Item | None], None]) -> None:
        """Remove a previously assigned handler."""
        self._handlers.discard(handler)

    def notify(self, item: Item | None) -> None:
        for handler in self._handlers:
            handler(item)

    def clear(self):
        self._selected_items.clear()
        self._focused_item = None
        self._hovered_item = None
        self.notify(None)



    def unselect_item(self, item: Item) -> None:
        """Unselect an item.

        If it's focused, it will be unfocused as well.
        """
        if item is self._focused_item:
            self._focused_item = None
        if item in self._selected_items:
            self._selected_items.discard(item)
            self.notify(item)

    def unselect_all(self) -> None:
        """Clearing the selected_item also clears the focused_item."""
        for item in list(self._selected_items):
            self.unselect_item(item)
        self.focused_item = None




